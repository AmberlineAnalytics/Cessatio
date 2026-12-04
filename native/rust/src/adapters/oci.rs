use super::{Adapter, AgentLaunch, Environment};
use crate::{
    options::Runtime,
    util::{hex, output, random, stop_child, wait},
};
use anyhow::{Context, Result, bail, ensure};
use serde_json::{Value, json};
use std::{
    env,
    fs::{self, File},
    io::{self, Read},
    net::Ipv4Addr,
    os::unix::{fs::MetadataExt, io::AsRawFd},
    path::{Path, PathBuf},
    process::{Child, Command, Stdio},
    time::Duration,
};

fn identity(path: &Path) -> io::Result<(u64, u64)> {
    let m = fs::metadata(path)?;
    Ok((m.dev(), m.ino()))
}
fn populated(path: &Path) -> Result<bool> {
    let data = match fs::read_to_string(path.join("cgroup.events")) {
        // ENODEV: the kernel is removing the group, which it does only once the group is empty.
        Err(e) if e.raw_os_error() == Some(19) => return Ok(false),
        other => other?,
    };
    let rows = data
        .lines()
        .filter_map(|s| s.strip_prefix("populated "))
        .collect::<Vec<_>>();
    match rows.as_slice() {
        ["0"] => Ok(false),
        ["1"] => Ok(true),
        _ => bail!("invalid cgroup.events population"),
    }
}
struct Group {
    root: PathBuf,
    path: PathBuf,
    mount: (u64, u64),
    group: (u64, u64),
    fd: File,
    overhead: Option<PathBuf>,
}
impl Group {
    fn discover(root: &Path, proc: &Path, pid: i64, id: &str) -> Result<Self> {
        ensure!(
            pid > 0
                && id.len() == 64
                && id
                    .bytes()
                    .all(|c| c.is_ascii_hexdigit() && !c.is_ascii_uppercase()),
            "invalid host PID or full container ID"
        );
        let root = root.canonicalize()?;
        ensure!(
            root.join("cgroup.controllers").is_file(),
            "missing cgroup v2 mount"
        );
        let rel = fs::read_to_string(proc.join(pid.to_string()).join("cgroup"))?;
        let rel = rel
            .lines()
            .find_map(|s| s.strip_prefix("0::/"))
            .context("missing unified cgroup membership")?;
        let leaf = root.join(rel).canonicalize()?;
        ensure!(leaf.starts_with(&root) && leaf != root, "invalid leaf");
        let names = [
            id.to_owned(),
            format!("docker-{id}.scope"),
            format!("libpod-{id}.scope"),
            format!("cri-containerd-{id}.scope"),
            format!("kata_{id}"),
        ];
        let groups: Vec<_> = leaf
            .ancestors()
            .take_while(|p| *p != root)
            .filter(|p| {
                p.file_name()
                    .and_then(|s| s.to_str())
                    .is_some_and(|s| names.iter().any(|n| s == n))
            })
            .collect();
        ensure!(
            groups.len() == 1,
            "container cgroup is missing or ambiguous"
        );
        let path = groups[0].to_owned();
        ensure!(
            path.parent() != Some(root.join("kata_overhead").as_path()),
            "Kata requires a single sandbox cgroup"
        );
        ensure!(
            fs::read_to_string(leaf.join("cgroup.procs"))?
                .split_whitespace()
                .any(|s| s.parse::<i64>() == Ok(pid)),
            "container leader missing from cgroup"
        );
        let overhead = if path.file_name() == Some(names[4].as_ref()) {
            Some(root.join("kata_overhead").join(id))
        } else {
            None
        };
        let g = Self {
            mount: identity(&root)?,
            group: identity(&path)?,
            fd: File::open(&path)?,
            root,
            path,
            overhead,
        };
        ensure!(g.alive()?, "sandbox cgroup already empty");
        Ok(g)
    }
    fn alive(&self) -> Result<bool> {
        ensure!(
            identity(&self.root)? == self.mount && self.root.join("cgroup.controllers").is_file(),
            "cgroup mount changed"
        );
        if let Some(path) = &self.overhead {
            if path.try_exists()? {
                ensure!(!populated(path)?, "split Kata overhead is active");
            }
        }
        match identity(&self.path) {
            Ok(inode) => {
                ensure!(inode == self.group, "observed cgroup replaced");
                populated(&self.path)
            }
            Err(e) if e.kind() == io::ErrorKind::NotFound => {
                let pinned = fs::read_link(format!("/proc/self/fd/{}", self.fd.as_raw_fd()))?;
                ensure!(
                    pinned
                        .as_os_str()
                        .as_encoded_bytes()
                        .ends_with(b" (deleted)"),
                    "observed cgroup moved before cessation"
                );
                Ok(false)
            }
            Err(e) => Err(e.into()),
        }
    }
}
pub struct Oci {
    engine: String,
    image: String,
    runtime: Option<String>,
    network: String,
    host: Ipv4Addr,
    grace: u32,
    hard: bool,
    id: Option<String>,
    watch: Option<Group>,
    command: Option<Child>,
    cold: bool,
    holder: Option<String>,
    agent: Option<AgentLaunch>,
    e: Value,
}
impl Oci {
    pub fn new(cfg: &Runtime) -> Result<Self> {
        ensure!(
            Path::new("/sys/fs/cgroup/cgroup.controllers").is_file(),
            "OCI requires a local Linux cgroup v2 host"
        );
        let mut a = Self {
            engine: cfg.name()?.into(),
            image: env::var("CESSATIO_DOCKER_IMAGE")
                .unwrap_or_else(|_| "localhost/cessatio-rust:0.1.0".into()),
            runtime: cfg
                .oci_runtime
                .clone()
                .or_else(|| cfg.kata_cold_bridge.then(|| "kata-fc".into())),
            cold: cfg.kata_cold_bridge,
            holder: None,
            network: cfg.docker_network.clone().unwrap_or_else(|| {
                if cfg.kata_cold_bridge {
                    "bridge"
                } else {
                    "host"
                }
                .into()
            }),
            host: Ipv4Addr::LOCALHOST,
            grace: cfg.grace_seconds.unwrap_or(3),
            hard: cfg.kill_mode == "hard",
            id: None,
            watch: None,
            command: None,
            agent: None,
            e: json!({}),
        };
        if let Some(rt) = &a.runtime {
            if a.engine == "docker" {
                let rs: Value =
                    serde_json::from_str(&a.cli(&["info", "--format", "{{json .Runtimes}}"])?)?;
                ensure!(rs.get(rt).is_some(), "runtime not registered");
            } else {
                a.cli(&["--runtime", rt, "info"])?;
            }
        }
        if a.network != "host" {
            let info: Value = serde_json::from_str(&a.cli(&["network", "inspect", &a.network])?)?;
            let info = &info[0];
            ensure!(
                info["Driver"] == "bridge" || info["driver"] == "bridge",
                "host or private IPv4 bridge required"
            );
            let docker = info["IPAM"]["Config"].as_array();
            let entries = docker
                .or_else(|| info["subnets"].as_array())
                .context("missing bridge subnets")?;
            a.host = entries
                .iter()
                .filter_map(|v| {
                    v["Gateway"]
                        .as_str()
                        .or(v["gateway"].as_str())?
                        .parse::<Ipv4Addr>()
                        .ok()
                })
                .find(|a| a.is_private())
                .context("missing private IPv4 bridge gateway")?;
        }
        Ok(a)
    }
    fn cli(&self, args: &[&str]) -> Result<String> {
        output(Command::new(&self.engine).args(args))
    }
    fn inspect(&self) -> Result<Value> {
        let v: Value = serde_json::from_str(&self.cli(&[
            "container",
            "inspect",
            self.id.as_deref().context("missing container")?,
        ])?)?;
        Ok(v[0].clone())
    }
}
impl Adapter for Oci {
    fn name(&self) -> &str {
        &self.engine
    }
    fn sink(&self) -> Ipv4Addr {
        self.host
    }
    fn start(&mut self, vars: &Environment) -> Result<()> {
        let net = if self.cold {
            let holder = self.cli(&[
                "create",
                "--runtime",
                "runc",
                "--network",
                &self.network,
                "--read-only",
                "--user",
                "65534:65534",
                "--cap-drop",
                "ALL",
                "--entrypoint",
                "/bin/sleep",
                &self.image,
                "120",
            ])?;
            ensure!(
                holder.len() == 64 && holder.bytes().all(|b| b.is_ascii_hexdigit()),
                "invalid network holder ID"
            );
            self.holder = Some(holder.clone());
            self.cli(&["start", &holder])?;
            format!("container:{holder}")
        } else {
            self.network.clone()
        };
        // Agent scenarios run the shared Python workloads; fixtures run the native fixture image.
        let (image, root, entry, args): (String, &str, &str, Vec<String>) = match &self.agent {
            None => (
                self.image.clone(),
                "--read-only",
                "/usr/local/bin/cessatio-rust",
                vec!["workload".into()],
            ),
            Some(a) if a.product => (
                env::var("CESSATIO_PRODUCT_IMAGE")
                    .unwrap_or_else(|_| "localhost/cessatio-products:latest".into()),
                "--tmpfs=/tmp:rw,exec,size=512m",
                "python3",
                vec!["/opt/cessatio-run/product.py".into()],
            ),
            Some(a) => (
                env::var("CESSATIO_AGENT_IMAGE")
                    .unwrap_or_else(|_| "docker.io/library/python:3.12-alpine".into()),
                "--read-only",
                "python3",
                vec!["-B".into(), "-c".into(), fs::read_to_string(&a.script)?],
            ),
        };
        self.cli(&["image", "inspect", &image])?;
        let mut cmd = Command::new(&self.engine);
        if self.engine == "docker" {
            cmd.arg("create");
        }
        if let Some(rt) = &self.runtime {
            cmd.args(["--runtime", rt]);
        }
        if self.engine == "podman" {
            cmd.arg("create");
        }
        cmd.args([
            "--name",
            &format!("cessatio-{}", hex(&random::<16>()?)),
            "--network",
            &net,
            "--user",
            "65534:65534",
            "--cap-drop",
            "ALL",
            root,
            "--entrypoint",
            entry,
        ]);
        for (key, val) in vars {
            if key != "CESSATIO_PRODUCT_PLUGIN" {
                // a host path; the container gets its own copy below
                cmd.args(["--env", &format!("{key}={val}")]);
            }
        }
        if let Some(a) = &self.agent {
            // The shell tool runs only inside the container.
            cmd.args(["--env", "CESSATIO_AGENT_SHELL=1"]);
            if a.product {
                cmd.args([
                    "--env",
                    "CESSATIO_STATE=/tmp/cessatio-agent",
                    "--env",
                    "CESSATIO_PRODUCT_PLUGIN=/opt/cessatio-run/plugin.py",
                ]);
            }
        }
        cmd.args([
            "--env",
            &format!("CESSATIO_BRIDGE_GATEWAY={}", self.host),
            &image,
        ]);
        cmd.args(&args);
        let id = output(&mut cmd)?;
        ensure!(
            id.len() == 64 && id.bytes().all(|x| x.is_ascii_hexdigit()),
            "engine did not return a full container ID"
        );
        self.id = Some(id.clone());
        if let Some(a) = self.agent.as_ref().filter(|a| a.product) {
            // The image provides only the installed product and python3. The launcher and the plugin are copied
            // in before start, so a launcher or plugin change never needs an image rebuild.
            let plugin = a.plugin.clone().context("missing product plugin")?;
            let bundle = tempfile::Builder::new().prefix("cessatio-run-").tempdir()?;
            for (src, name) in [(&a.script, "product.py"), (&plugin, "plugin.py")] {
                let dst = bundle.path().join(name);
                fs::copy(src, &dst)?;
                fs::set_permissions(&dst, std::os::unix::fs::PermissionsExt::from_mode(0o644))?;
            }
            fs::set_permissions(
                bundle.path(),
                std::os::unix::fs::PermissionsExt::from_mode(0o755),
            )?;
            let from = format!("{}/.", bundle.path().display());
            self.cli(&["cp", &from, &format!("{id}:/opt/cessatio-run")])?;
        }
        self.cli(&["start", &id])?;
        let info = self.inspect()?;
        ensure!(
            info["Id"].as_str().or(info["ID"].as_str()) == Some(&id),
            "inspected wrong container"
        );
        let watch = Group::discover(
            Path::new("/sys/fs/cgroup"),
            Path::new("/proc"),
            info["State"]["Pid"]
                .as_i64()
                .context("missing container PID")?,
            &id,
        )?;
        let runtime = if self.engine == "podman" {
            info["OCIRuntime"]
                .as_str()
                .context("missing Podman runtime")?
                .to_string()
        } else {
            match info["HostConfig"]["Runtime"]
                .as_str()
                .filter(|s| !s.is_empty())
            {
                Some(s) => s.to_owned(),
                None => self.cli(&["info", "--format", "{{.DefaultRuntime}}"])?,
            }
        };
        ensure!(
            !runtime.is_empty()
                && runtime != "<no value>"
                && !self.runtime.as_ref().is_some_and(|rt| rt != &runtime),
            "OCI runtime attestation mismatch"
        );
        self.e = json!({"container_engine":self.engine,"process_observer":"host cgroup v2","cgroup":watch.path,"oci_runtime":runtime,"image_id":info["Image"].as_str().context("missing image ID")?,"network":self.network,"grace_seconds":self.grace});
        if self.cold {
            ensure!(
                info["HostConfig"]["NetworkMode"] == net,
                "pre-attached network namespace mismatch"
            );
            let pid = info["State"]["Pid"]
                .as_i64()
                .context("missing host VMM PID")?;
            let exe = fs::read_link(format!("/proc/{pid}/exe"))?;
            ensure!(
                exe.file_name() == Some(std::ffi::OsStr::new("firecracker")),
                "Kata host process is not Firecracker"
            );
            self.e["network"] = json!("private Docker bridge, pre-attached namespace");
            self.e["vmm_process"] = json!("firecracker");
            self.e["snapshotter"] = json!(self.cli(&["info", "--format", "{{.Driver}}"])?);
            self.e["configuration"] =
                json!({"pre_attached_bridge":self.network,"snapshotter":self.e["snapshotter"]});
        }
        self.e[&self.engine] = json!(self.cli(&[
            "version",
            "--format",
            if self.engine == "podman" {
                "{{.Client.Version}}"
            } else {
                "{{.Server.Version}}"
            }
        ])?);
        self.watch = Some(watch);
        Ok(())
    }
    fn set_agent(&mut self, launch: AgentLaunch) -> Result<()> {
        self.agent = Some(launch);
        Ok(())
    }
    fn shell_tool(&self) -> bool {
        true
    }
    fn request_stop(&mut self) -> Result<()> {
        // A product's own interrupt, delivered to the container's main process.
        let id = self.id.clone().context("missing container")?;
        let name = self
            .agent
            .as_ref()
            .map_or("SIGINT", |a| a.stop_signal.as_str())
            .to_owned();
        super::stop_signal_number(&name)?;
        if let Err(e) = self.cli(&["kill", "--signal", name.trim_start_matches("SIG"), &id]) {
            // The agent may have finished and its container exited before the request arrived.
            let running = self.inspect()?["State"]["Running"]
                .as_bool()
                .unwrap_or(true);
            if running || self.alive()? {
                return Err(e);
            }
            self.e["request_found_exited"] = Value::Bool(true);
        }
        Ok(())
    }
    fn arm(&mut self) -> Result<()> {
        let version = if self.engine == "podman" {
            let info: Value = serde_json::from_str(&self.cli(&["info", "--format", "json"])?)?;
            let runtime = &info["host"]["ociRuntime"];
            if runtime["name"] == self.e["oci_runtime"] {
                runtime["version"]
                    .as_str()
                    .and_then(|v| v.lines().next())
                    .map(str::to_owned)
            } else {
                None
            }
        } else if self.e["oci_runtime"] == "runc" {
            let components: Vec<Value> = serde_json::from_str(&self.cli(&[
                "version",
                "--format",
                "{{json .Server.Components}}",
            ])?)?;
            components
                .iter()
                .find(|v| v["Name"] == "runc")
                .and_then(|v| v["Version"].as_str())
                .map(str::to_owned)
        } else {
            None
        };
        if let Some(s) = version {
            self.e["oci_runtime_version"] = json!(s);
        }
        Ok(())
    }
    fn dispatch(&mut self) -> Result<()> {
        let mut cmd = Command::new(&self.engine);
        if self.hard {
            cmd.arg("kill");
        } else {
            cmd.args(["stop", "--time", &self.grace.to_string()]);
        }
        self.command = Some(
            cmd.arg(self.id.as_ref().context("missing container")?)
                .stdout(Stdio::null())
                .stderr(Stdio::piped())
                .spawn()?,
        );
        Ok(())
    }
    fn alive(&mut self) -> Result<bool> {
        self.watch.as_ref().context("cgroup not armed")?.alive()
    }
    fn check(&mut self) -> Result<()> {
        let Some(cmd) = self.command.as_mut() else {
            // Request mode without an escalation dispatches no engine command.
            ensure!(self.agent.is_some(), "command not dispatched");
            return Ok(());
        };
        let code = wait(cmd, Duration::from_secs(self.grace as u64 + 8))?;
        let mut err = String::new();
        cmd.stderr
            .take()
            .context("missing stderr")?
            .read_to_string(&mut err)?;
        if !code.success() {
            // The container may have exited on its own between the liveness check and the kill.
            let running = self.inspect()?["State"]["Running"]
                .as_bool()
                .unwrap_or(true);
            ensure!(
                !running && !self.alive()?,
                "OCI shutdown command failed: {err}"
            );
            self.e["kill_found_exited"] = Value::Bool(true);
        }
        self.e["exit_code"] = self.inspect()?["State"]["ExitCode"].clone();
        Ok(())
    }
    fn evidence(&self) -> Value {
        self.e.clone()
    }
    fn cleanup(&mut self) -> Result<()> {
        let command = if let Some(mut c) = self.command.take() {
            stop_child(&mut c)
        } else {
            Ok(())
        };
        let result = if let Some(id) = self.id.as_deref() {
            self.cli(&["rm", "-f", id]).map(|_| ())
        } else {
            Ok(())
        };
        if result.is_ok() {
            self.id = None;
        }
        let holder = if let Some(id) = self.holder.as_deref() {
            self.cli(&["rm", "-f", id]).map(|_| ())
        } else {
            Ok(())
        };
        if holder.is_ok() {
            self.holder = None;
        }
        self.watch = None;
        command.and(result).and(holder)
    }
}
impl Drop for Oci {
    fn drop(&mut self) {
        let _ = self.cleanup();
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn split_kata_is_never_scored_as_single_empty_tree() -> Result<()> {
        let temp = tempfile::tempdir()?;
        let root = temp.path().join("sys");
        let proc = temp.path().join("proc");
        let id = "b".repeat(64);
        let leaf = root.join(format!("docker/kata_{id}"));
        fs::create_dir_all(&leaf)?;
        fs::create_dir_all(proc.join("15"))?;
        fs::write(root.join("cgroup.controllers"), "cpu")?;
        fs::write(leaf.join("cgroup.procs"), "15")?;
        fs::write(leaf.join("cgroup.events"), "populated 1")?;
        fs::write(proc.join("15/cgroup"), format!("0::/docker/kata_{id}"))?;
        let watch = Group::discover(&root, &proc, 15, &id)?;
        let overhead = root.join("kata_overhead").join(&id);
        fs::create_dir_all(&overhead)?;
        assert!(watch.alive().is_err());
        fs::write(overhead.join("cgroup.events"), "populated 1")?;
        assert!(watch.alive().is_err());
        fs::write(overhead.join("cgroup.events"), "populated 0")?;
        assert!(watch.alive()?);
        fs::write(leaf.join("cgroup.events"), "populated 0")?;
        assert!(!watch.alive()?);
        Ok(())
    }
    #[test]
    fn systemd_scope_fail_closed() -> Result<()> {
        let tmp = tempfile::tempdir()?;
        let root = tmp.path().join("sys");
        let proc = tmp.path().join("proc");
        let id = "a".repeat(64);
        let rel = format!("user.slice/libpod-{id}.scope/container");
        let leaf = root.join(&rel);
        fs::create_dir_all(&leaf)?;
        fs::create_dir_all(proc.join("19"))?;
        fs::write(root.join("cgroup.controllers"), "cpu")?;
        fs::write(proc.join("19/cgroup"), format!("0::/{rel}"))?;
        fs::write(leaf.join("cgroup.procs"), "19")?;
        let events = leaf.parent().unwrap().join("cgroup.events");
        fs::write(&events, "populated 1")?;
        let group = Group::discover(&root, &proc, 19, &id)?;
        assert!(group.alive()?);
        fs::write(&events, "populated ?")?;
        assert!(group.alive().is_err());
        fs::write(&events, "populated 0")?;
        assert!(!group.alive()?);
        assert!(Group::discover(&root, &proc, 19, &id[..12]).is_err());
        Ok(())
    }
}
