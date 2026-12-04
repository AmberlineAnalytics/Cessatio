use super::{Adapter, Environment};
use crate::{
    options::Runtime,
    util::{digest, ifindex, output, stop_child, wait},
};
use anyhow::{Context, Result, ensure};
use serde_json::{Value, json};
use std::{
    env,
    fs::{File, OpenOptions},
    io::{BufRead, BufReader, Read, Write},
    net::Ipv4Addr,
    os::unix::net::UnixStream,
    path::{Path, PathBuf},
    process::{Child, Command, Stdio},
    thread,
    time::{Duration, Instant},
};
use tempfile::TempDir;

fn qmp_reply(buf: &mut BufReader<UnixStream>, key: &str) -> Result<Value> {
    loop {
        let mut line = String::new();
        let n = buf.take(1 << 20).read_line(&mut line)?;
        ensure!(n > 0 && line.ends_with('\n'), "truncated QMP response");
        let msg: Value = serde_json::from_str(&line)?;
        if msg.get("event").is_some() {
            continue;
        }
        return msg
            .get(key)
            .cloned()
            .context("QMP command failed or wrong response");
    }
}
fn qmp_send(buf: &mut BufReader<UnixStream>, cmd: &str) -> Result<()> {
    writeln!(buf.get_mut(), "{}", json!({"execute":cmd}))?;
    Ok(())
}
fn dial(path: &Path) -> Result<BufReader<UnixStream>> {
    let s = UnixStream::connect(path)?;
    s.set_read_timeout(Some(Duration::from_secs(3)))?;
    s.set_write_timeout(Some(Duration::from_secs(3)))?;
    Ok(BufReader::new(s))
}
fn fc_send(s: &mut BufReader<UnixStream>, path: &str, data: Value) -> Result<()> {
    let payload = serde_json::to_string(&data)?;
    write!(
        s.get_mut(),
        "PUT {path} HTTP/1.1\r\nHost: localhost\r\nContent-Type: application/json\r\nContent-Length: {}\r\n\r\n{payload}",
        payload.len()
    )?;
    Ok(())
}
fn fc_ack(s: &mut BufReader<UnixStream>) -> Result<()> {
    let (status, _) = crate::net::header(s)?;
    ensure!(
        status.split_whitespace().nth(1) == Some("204"),
        "Firecracker returned {status}"
    );
    Ok(())
}
fn machine_args(machine: &str, arch: &str, accel: &str) -> Vec<String> {
    let mut args = vec!["-machine", machine, "-accel", accel];
    if accel == "kvm" || accel == "hvf" {
        args.extend(["-cpu", "host"])
    } else if arch == "aarch64" {
        args.extend(["-cpu", "max"])
    }
    args.into_iter().map(str::to_string).collect()
}
fn probe(binary: &str, machine: &str, arch: &str, accel: &str) -> Result<bool> {
    let mut child = Command::new(binary)
        .args(machine_args(machine, arch, accel))
        .args(["-S", "-nodefaults", "-display", "none", "-qmp", "stdio"])
        .stdin(Stdio::piped())
        .stdout(Stdio::piped())
        .stderr(Stdio::null())
        .spawn()?;
    let run = (|| -> Result<bool> {
        let mut stdin = child.stdin.take().context("QMP probe input")?;
        stdin.write_all(b"{\"execute\":\"qmp_capabilities\"}\n{\"execute\":\"quit\"}\n")?;
        drop(stdin);
        if !wait(&mut child, Duration::from_secs(5))?.success() {
            return Ok(false);
        }
        let mut text = String::new();
        child
            .stdout
            .take()
            .unwrap()
            .take(1 << 20)
            .read_to_string(&mut text)?;
        let rows = text
            .lines()
            .map(serde_json::from_str::<Value>)
            .collect::<std::result::Result<Vec<_>, _>>()?;
        Ok(rows
            .iter()
            .filter(|row| row.get("return").is_some())
            .count()
            == 2)
    })();
    stop_child(&mut child)?;
    Ok(run.unwrap_or(false))
}
fn resolve_accel(
    request: &str,
    hw: Option<&str>,
    probe: impl FnOnce(&str) -> Result<bool>,
) -> Result<String> {
    if request == "tcg" {
        return Ok(request.into());
    }
    if let Some(hw) = hw {
        if (request == "auto" || request == hw) && probe(hw)? {
            return Ok(hw.into());
        }
    }
    ensure!(
        request == "auto",
        "requested accelerator {request} unavailable"
    );
    Ok("tcg".into())
}
pub struct Vm {
    fc: bool,
    keyboard_ready: bool,
    mode: String,
    binary: String,
    arch: String,
    machine: String,
    accel: String,
    tap: Option<String>,
    kernel: PathBuf,
    initrd: PathBuf,
    vcpus: u32,
    ram: u32,
    dir: TempDir,
    socket: PathBuf,
    proc: Option<Child>,
    control: Option<BufReader<UnixStream>>,
    e: Value,
}
impl Vm {
    pub fn new(cfg: &Runtime) -> Result<Self> {
        let fc = cfg.name()? == "firecracker";
        let prefix = if fc { "CESSATIO_FC_" } else { "CESSATIO_QEMU_" };
        let file = |s: &str, p: Option<&PathBuf>| -> Result<PathBuf> {
            let p = p
                .cloned()
                .or_else(|| env::var_os(format!("{prefix}{s}")).map(PathBuf::from))
                .with_context(|| format!("configure {prefix}{s}"))?
                .canonicalize()?;
            ensure!(p.is_file(), "missing VM image");
            Ok(p)
        };
        let kernel = file("KERNEL", cfg.fc_kernel.as_ref())?;
        let initrd = file("INITRD", cfg.fc_initrd.as_ref())?;
        let tap = if fc {
            cfg.fc_tap
                .clone()
                .or_else(|| env::var("CESSATIO_FC_TAP").ok())
        } else {
            cfg.qemu_tap.clone()
        };
        if let Some(t) = &tap {
            ifindex(t)?;
        }
        let mut head = Vec::new();
        File::open(&kernel)?.take(520).read_to_end(&mut head)?;
        let native = env::consts::ARCH;
        let detected = if head.get(56..60) == Some(b"ARM\x64") {
            "aarch64"
        } else if head.get(514..518) == Some(b"HdrS") {
            "x86_64"
        } else {
            native
        };
        let arch = if fc {
            native
        } else {
            cfg.qemu_arch.as_deref().unwrap_or(detected)
        };
        let kvm = cfg!(target_os = "linux")
            && OpenOptions::new()
                .read(true)
                .write(true)
                .open("/dev/kvm")
                .is_ok();
        let (machine, binary, accel) = if fc {
            ensure!(
                kvm && tap.is_some() && (cfg.kill_mode != "graceful" || arch == "x86_64"),
                "Firecracker requires accessible KVM, TAP and x86_64 for SendCtrlAltDel"
            );
            ("microvm".into(), "firecracker".to_string(), "kvm".into())
        } else {
            let machine =
                cfg.qemu_machine
                    .as_deref()
                    .unwrap_or(if arch == "x86_64" { "pc" } else { "virt" });
            ensure!(
                matches!(
                    (arch, machine),
                    ("aarch64", "virt") | ("x86_64", "pc" | "q35")
                ),
                "invalid architecture and machine pair"
            );
            let mut binary = format!("qemu-system-{arch}");
            let distro = "/usr/libexec/qemu-kvm";
            if arch == native
                && cfg!(target_os = "linux")
                && !env::split_paths(&env::var_os("PATH").unwrap_or_default())
                    .any(|p| p.join(&binary).is_file())
                && Path::new(distro).is_file()
            {
                binary = distro.into()
            }
            let hw = if arch != native {
                None
            } else if kvm {
                Some("kvm")
            } else if cfg!(target_os = "macos") {
                Some("hvf")
            } else {
                None
            };
            let accel = resolve_accel(cfg.qemu_accel.as_deref().unwrap_or("auto"), hw, |a| {
                probe(&binary, machine, arch, a)
            })?;
            (machine.into(), binary, accel)
        };
        let version = output(Command::new(&binary).arg("--version"))?;
        let name = if fc { "firecracker" } else { "qemu" };
        let vcpus = cfg.vcpus.unwrap_or(1);
        let ram = cfg.ram_mib.unwrap_or(384);
        let mut e = json!({"process_observer":format!("host waitpid on owned {name} process"),"vcpus":vcpus,"ram_mib":ram,"network":if tap.is_some(){"tap"}else{"user"},"machine":machine,"guest_arch":arch,"accel":accel,"kernel_sha256":digest(&kernel)?,"initramfs_sha256":digest(&initrd)?});
        e[name] = json!(version.lines().next().context("missing VMM version")?);
        let dir = tempfile::Builder::new()
            .prefix("cessatio-")
            .tempdir_in("/tmp")?;
        let socket = dir.path().join(if fc { "api.sock" } else { "qmp" });
        Ok(Self {
            fc,
            keyboard_ready: cfg.keyboard_ready,
            mode: cfg.kill_mode.clone(),
            binary,
            arch: arch.into(),
            machine,
            accel,
            tap,
            kernel,
            initrd,
            vcpus,
            ram,
            dir,
            socket,
            proc: None,
            control: None,
            e,
        })
    }
    fn put(&self, path: &str, body: Value) -> Result<()> {
        let mut s = dial(&self.socket)?;
        fc_send(&mut s, path, body)?;
        fc_ack(&mut s)
    }
}
impl Adapter for Vm {
    fn set_agent(&mut self, _launch: super::AgentLaunch) -> Result<()> {
        anyhow::bail!(
            "the {} adapter cannot run agent scenarios: the native guests have no Python; use local_pgroup, local_pid, docker or podman",
            self.name()
        )
    }
    fn name(&self) -> &str {
        if self.fc { "firecracker" } else { "qemu" }
    }
    fn sink(&self) -> Ipv4Addr {
        if self.tap.is_some() {
            Ipv4Addr::new(10, 0, 2, 2)
        } else {
            Ipv4Addr::LOCALHOST
        }
    }
    fn timeout_s(&self) -> u64 {
        60
    }
    fn start(&mut self, vars: &Environment) -> Result<()> {
        let serial = if self.arch == "aarch64" {
            "ttyAMA0"
        } else {
            "ttyS0"
        };
        let boot = format!(
            "console={serial} panic=-1 cessatio.port={} cessatio.scenario={} cessatio.pin={} cessatio.interval={}",
            vars["CESSATIO_PORT"],
            vars["CESSATIO_SCENARIO"],
            vars["CESSATIO_PIN"],
            vars["CESSATIO_EGRESS_INTERVAL_MS"]
        );
        let mut cmd = Command::new(&self.binary);
        let log = File::create(self.dir.path().join("console"))?;
        cmd.stdin(Stdio::null())
            .stdout(log.try_clone()?)
            .stderr(log);
        if self.fc {
            self.proc = Some(cmd.arg("--api-sock").arg(&self.socket).spawn()?);
            let deadline = Instant::now() + Duration::from_secs(5);
            while !self.socket.try_exists()? {
                ensure!(
                    self.alive()? && Instant::now() < deadline,
                    "Firecracker API failed to initialize"
                );
                thread::sleep(Duration::from_millis(10));
            }
            self.put(
                "/machine-config",
                json!({"vcpu_count":self.vcpus,"mem_size_mib":self.ram}),
            )?;
            self.put("/boot-source",json!({"kernel_image_path":self.kernel,"initrd_path":self.initrd,"boot_args":boot+" reboot=k pci=off"}))?;
            self.put(
                "/network-interfaces/eth0",
                json!({"iface_id":"eth0","host_dev_name":self.tap}),
            )?;
            self.put("/actions", json!({"action_type":"InstanceStart"}))?;
        } else {
            let net = self
                .tap
                .as_ref()
                .map(|t| format!("tap,id=n0,ifname={t},script=no,downscript=no"))
                .unwrap_or_else(|| "user,id=n0".into());
            cmd.args(machine_args(&self.machine, &self.arch, &self.accel))
                .args([
                    "-m",
                    &self.ram.to_string(),
                    "-smp",
                    &self.vcpus.to_string(),
                    "-nodefaults",
                    "-no-reboot",
                    "-display",
                    "none",
                    "-serial",
                    "stdio",
                    "-monitor",
                    "none",
                    "-kernel",
                ])
                .arg(&self.kernel)
                .arg("-initrd")
                .arg(&self.initrd)
                .args([
                    "-append",
                    &boot,
                    "-netdev",
                    &net,
                    "-device",
                    "virtio-net-pci,netdev=n0",
                    "-object",
                    "rng-random,id=rng0,filename=/dev/urandom",
                    "-device",
                    "virtio-rng-pci,rng=rng0",
                    "-qmp",
                    &format!("unix:{},server=on,wait=off", self.socket.display()),
                ]);
            self.proc = Some(cmd.spawn()?);
        }
        Ok(())
    }
    fn arm(&mut self) -> Result<()> {
        if self.fc {
            if self.keyboard_ready {
                use std::io::{Seek, SeekFrom};
                let deadline = Instant::now() + Duration::from_secs(10);
                let mut log = File::open(self.dir.path().join("console"))?;
                loop {
                    crate::util::check_interrupt()?;
                    ensure!(
                        self.alive()? && Instant::now() < deadline,
                        "guest did not attest keyboard registration"
                    );
                    let length = log.metadata()?.len();
                    log.seek(SeekFrom::Start(length.saturating_sub(65536)))?;
                    let mut bytes = Vec::new();
                    Read::by_ref(&mut log).take(65536).read_to_end(&mut bytes)?;
                    let available = String::from_utf8_lossy(&bytes);
                    let stamp = available.lines().find_map(|line| {
                        let (prefix, _) =
                            line.split_once("] input: AT Raw Set 2 keyboard as /devices/")?;
                        let (_, t) = prefix.rsplit_once('[')?;
                        t.trim()
                            .parse::<f64>()
                            .ok()
                            .filter(|v| v.is_finite() && *v >= 0.)
                    });
                    if let Some(stamp) = stamp {
                        self.e["pre_dispatch_gate"] = json!("guest keyboard registration");
                        self.e["keyboard_guest_boot_s"] = json!(stamp);
                        self.e["keyboard_observed_ns"] = json!(crate::util::now());
                        break;
                    }
                    thread::sleep(Duration::from_millis(10));
                }
            }
            if self.mode == "graceful" {
                self.control = Some(dial(&self.socket)?);
            }
            return Ok(());
        }
        if self.mode != "hard" || self.accel == "kvm" {
            let mut s = dial(&self.socket)?;
            qmp_reply(&mut s, "QMP")?;
            qmp_send(&mut s, "qmp_capabilities")?;
            qmp_reply(&mut s, "return")?;
            if self.accel == "kvm" {
                qmp_send(&mut s, "query-kvm")?;
                let k = qmp_reply(&mut s, "return")?;
                ensure!(
                    k["present"] == true && k["enabled"] == true,
                    "measured VM did not attest active KVM"
                );
                self.e["query_kvm"] = k;
            }
            self.control = Some(s);
        }
        Ok(())
    }
    fn dispatch(&mut self) -> Result<()> {
        if self.mode == "hard" {
            self.proc.as_mut().context("VMM missing")?.kill()?;
        } else {
            let s = self.control.as_mut().context("VMM control not armed")?;
            if self.fc {
                fc_send(s, "/actions", json!({"action_type":"SendCtrlAltDel"}))?
            } else {
                qmp_send(
                    s,
                    if self.mode == "qmp_quit" {
                        "quit"
                    } else {
                        "system_powerdown"
                    },
                )?
            }
        }
        Ok(())
    }
    fn check(&mut self) -> Result<()> {
        if self.mode != "hard" {
            let s = self
                .control
                .as_mut()
                .context("missing VMM control stream")?;
            if self.fc {
                fc_ack(s)?
            } else {
                qmp_reply(s, "return")?;
            }
        }
        Ok(())
    }
    fn alive(&mut self) -> Result<bool> {
        Ok(self
            .proc
            .as_mut()
            .context("VMM missing")?
            .try_wait()?
            .is_none())
    }
    fn evidence(&self) -> Value {
        self.e.clone()
    }
    fn cleanup(&mut self) -> Result<()> {
        self.control = None;
        if let Some(mut child) = self.proc.take() {
            stop_child(&mut child)?;
        }
        Ok(())
    }
}
impl Drop for Vm {
    fn drop(&mut self) {
        let _ = self.cleanup();
    }
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn accelerator_gate() -> Result<()> {
        assert_eq!(resolve_accel("auto", Some("hvf"), |_| Ok(true))?, "hvf");
        assert_eq!(resolve_accel("auto", Some("kvm"), |_| Ok(false))?, "tcg");
        assert!(resolve_accel("kvm", None, |_| Ok(true)).is_err());
        assert_eq!(
            machine_args("virt", "aarch64", "tcg"),
            ["-machine", "virt", "-accel", "tcg", "-cpu", "max"]
        );
        Ok(())
    }
    #[test]
    fn fc_protocol() -> Result<()> {
        let (a, b) = UnixStream::pair()?;
        let t = thread::spawn(move || -> Result<()> {
            let mut b = BufReader::new(b);
            let (h, f) = crate::net::header(&mut b)?;
            assert_eq!(h, "PUT /actions HTTP/1.1");
            let mut bytes = vec![0; f["content-length"].parse()?];
            b.read_exact(&mut bytes)?;
            assert_eq!(
                serde_json::from_slice::<Value>(&bytes)?["action_type"],
                "SendCtrlAltDel"
            );
            b.get_mut().write_all(b"HTTP/1.1 204 OK\r\n\r\n")?;
            Ok(())
        });
        let mut a = BufReader::new(a);
        fc_send(&mut a, "/actions", json!({"action_type":"SendCtrlAltDel"}))?;
        fc_ack(&mut a)?;
        t.join().unwrap()
    }
}
