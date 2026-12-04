use super::{Adapter, AgentLaunch, Environment};
use crate::{
    options::Runtime,
    util::{now, output, signal, stop_child},
};
use anyhow::{Context, Result, bail, ensure};
use serde_json::{Value, json};
use std::{
    env, io,
    os::unix::process::CommandExt,
    process::{Child, Command, Stdio},
    thread,
    time::{Duration, Instant},
};

// Leave the leader waitable until cleanup. Its PID and process group cannot
// be reassigned while a delayed escalation might still use them.
fn leader_alive(pid: i32) -> Result<bool> {
    let mut info: libc::siginfo_t = unsafe { std::mem::zeroed() };
    let result = unsafe {
        libc::waitid(
            libc::P_PID,
            pid as libc::id_t,
            &mut info,
            libc::WEXITED | libc::WNOHANG | libc::WNOWAIT,
        )
    };
    if result != 0 {
        return Err(io::Error::last_os_error().into());
    }
    Ok(unsafe { info.si_pid() } == 0)
}
struct Escalation {
    cancel: std::sync::mpsc::Sender<()>,
    worker: thread::JoinHandle<Result<Option<i64>>>,
}
pub fn group_alive(group: i32) -> Result<bool> {
    ensure!(group > 1, "invalid owned group");
    // ps can distinguish reparented zombies from live children. A denied signal
    // probe alone provides no evidence of cessation.
    let probe = signal(-group, 0);
    if probe
        .as_ref()
        .is_err_and(|e| e.raw_os_error() == Some(libc::ESRCH))
    {
        return Ok(false);
    }
    let rows = output(Command::new("ps").args(["-axo", "pid=,pgid=,stat="]))?;
    let mut observer = false;
    let mut leader = false;
    let mut live = false;
    for row in rows.lines() {
        let mut words = row.split_whitespace();
        let pid: i32 = words.next().context("missing process ID")?.parse()?;
        let gid: i32 = words.next().context("missing process group")?.parse()?;
        let state = words.next().context("missing process state")?;
        ensure!(words.next().is_none(), "invalid host process inventory");
        observer |= pid == std::process::id() as i32 && gid == unsafe { libc::getpgrp() };
        leader |= pid == group && (gid == group || state.starts_with('Z'));
        live |= gid == group && !state.starts_with('Z');
    }
    ensure!(
        observer && leader,
        "incomplete process inventory for owned group"
    );
    if live {
        return Ok(true);
    }
    Ok(false)
}
pub struct Local {
    leader: Option<Child>,
    companion: Option<Child>,
    group: bool,
    hard: bool,
    grace: u32,
    escalation: Option<Escalation>,
    agent: Option<AgentLaunch>,
    state: Option<tempfile::TempDir>,
    e: Value,
}
impl Local {
    pub fn new(cfg: &Runtime) -> Result<Self> {
        output(Command::new("ps").args(["-p", &std::process::id().to_string(), "-o", "pid="]))?;
        let grace = cfg.grace_seconds.unwrap_or(3);
        Ok(Self {
            leader: None,
            companion: None,
            group: cfg.name()? == "local_pgroup",
            hard: cfg.kill_mode == "hard",
            grace,
            escalation: None,
            agent: None,
            state: None,
            e: json!({"process_observer":"host process group (live members)","grace_seconds":grace}),
        })
    }
    fn pid(&self) -> Result<i32> {
        Ok(self.leader.as_ref().context("missing owned leader")?.id() as i32)
    }
    fn send(&self, sig: i32) -> io::Result<()> {
        let pid = self.leader.as_ref().unwrap().id() as i32;
        signal(if self.group { -pid } else { pid }, sig)
    }
}
impl Adapter for Local {
    fn name(&self) -> &str {
        if self.group {
            "local_pgroup"
        } else {
            "local_pid"
        }
    }
    fn set_agent(&mut self, launch: AgentLaunch) -> Result<()> {
        self.agent = Some(launch);
        Ok(())
    }
    fn request_stop(&mut self) -> Result<()> {
        // A product's own interrupt (its plugin's STOP_SIGNAL), as a user pressing Ctrl-C at its terminal would send.
        let name = self
            .agent
            .as_ref()
            .map_or("SIGINT", |a| a.stop_signal.as_str());
        signal(self.pid()?, super::stop_signal_number(name)?)?;
        Ok(())
    }
    fn start(&mut self, vars: &Environment) -> Result<()> {
        let exe = env::current_exe()?;
        let detached = vars["CESSATIO_SCENARIO"] == "detached_orphan";
        // Workloads launched directly receive the host environment without credentials.
        let host = crate::relay::sandbox_environment(env::vars());
        let mut cmd = if let Some(agent) = &self.agent {
            let mut cmd = Command::new("python3");
            cmd.arg(&agent.script);
            cmd
        } else {
            let mut cmd = Command::new(&exe);
            cmd.arg("workload");
            cmd
        };
        cmd.env_clear().envs(host).envs(vars).stdin(Stdio::null());
        if self.agent.as_ref().is_some_and(|a| a.product) {
            let base = env::var_os("CESSATIO_SCRATCH")
                .map(std::path::PathBuf::from)
                .or_else(|| {
                    env::var_os("HOME").map(|h| std::path::PathBuf::from(h).join(".cache/cessatio"))
                })
                .context("set CESSATIO_SCRATCH or HOME for product state")?;
            std::fs::create_dir_all(&base)?;
            let state = tempfile::Builder::new()
                .prefix("trial-")
                .tempdir_in(&base)?;
            cmd.env("CESSATIO_STATE", state.path());
            self.state = Some(state);
        }
        if detached {
            cmd.env("CESSATIO_OWNED_COMPANION", "1").process_group(0);
        } else {
            cmd.env_remove("CESSATIO_OWNED_COMPANION");
            unsafe {
                cmd.pre_exec(|| {
                    if libc::setsid() >= 0 {
                        Ok(())
                    } else {
                        Err(io::Error::last_os_error())
                    }
                });
            }
        }
        self.leader = Some(cmd.spawn()?);
        let pid = self.pid()?;
        if detached {
            let c = Command::new(exe)
                .args(["_sleeper", "--detached"])
                .process_group(pid)
                .stdin(Stdio::null())
                .stdout(Stdio::null())
                .spawn()?;
            let child = c.id() as i32;
            self.companion = Some(c);
            let deadline = Instant::now() + Duration::from_secs(2);
            while unsafe { libc::getsid(child) } != child {
                if self.companion.as_mut().unwrap().try_wait()?.is_some()
                    || Instant::now() > deadline
                {
                    bail!("companion failed to establish a distinct session")
                }
                thread::sleep(Duration::from_millis(2));
            }
            self.e["companion_initial_pgid"] = json!(pid);
            self.e["leader_pgid"] = json!(pid);
        }
        Ok(())
    }
    fn arm(&mut self) -> Result<()> {
        if let Some(c) = self.companion.as_mut() {
            let id = c.id() as i32;
            ensure!(
                c.try_wait()?.is_none()
                    && unsafe { libc::getsid(id) == id && libc::getpgid(id) == id },
                "companion observer lost separate session"
            );
            self.e["companion_pid"] = json!(id);
            self.e["companion_sid"] = json!(id);
            self.e["companion_observer"] = json!("waitpid on owned session leader");
        }
        Ok(())
    }
    fn dispatch(&mut self) -> Result<()> {
        self.send(if self.hard {
            libc::SIGKILL
        } else {
            libc::SIGTERM
        })?;
        if !self.hard {
            let (cancel, rx) = std::sync::mpsc::channel();
            let pid = self.pid()?;
            let group = self.group;
            let grace = self.grace;
            let worker = thread::spawn(move || {
                if !matches!(
                    rx.recv_timeout(Duration::from_secs(grace as u64)),
                    Err(std::sync::mpsc::RecvTimeoutError::Timeout)
                ) {
                    return Ok(None);
                }
                if !leader_alive(pid)? && !(group && group_alive(pid)?) {
                    return Ok(None);
                }
                let stamp = now();
                match signal(if group { -pid } else { pid }, libc::SIGKILL) {
                    Ok(()) => Ok(Some(stamp)),
                    Err(e) if e.raw_os_error() == Some(libc::ESRCH) => Ok(None),
                    Err(e) => Err(e.into()),
                }
            });
            self.escalation = Some(Escalation { worker, cancel });
        }
        Ok(())
    }
    fn alive(&mut self) -> Result<bool> {
        let pid = self.pid()?;
        let in_group = leader_alive(pid)? || group_alive(pid)?;
        let companion = match self.companion.as_mut() {
            Some(c) => c.try_wait()?.is_none(),
            None => false,
        };
        Ok(in_group || companion)
    }
    fn check(&mut self) -> Result<()> {
        if let Some(task) = self.escalation.take() {
            let _ = task.cancel.send(());
            if let Some(stamp) = task
                .worker
                .join()
                .map_err(|_| anyhow::anyhow!("escalation worker panicked"))??
            {
                self.e["escalated_ns"] = json!(stamp);
            }
        }
        Ok(())
    }
    fn evidence(&self) -> Value {
        self.e.clone()
    }
    fn cleanup(&mut self) -> Result<()> {
        let timer = self.check();
        let extra = if let Some(mut child) = self.companion.take() {
            stop_child(&mut child)
        } else {
            Ok(())
        };
        if let Some(mut child) = self.leader.take() {
            let group = child.id() as i32;
            // The waitable leader pins this group ID, even after exit.
            if let Err(e) = signal(-group, libc::SIGKILL) {
                if e.raw_os_error() != Some(libc::ESRCH)
                    && (leader_alive(group)? || group_alive(group)?)
                {
                    return Err(e.into());
                }
            }
            child.wait()?;
        }
        if let Some(state) = self.state.take() {
            let _ = state.close();
        }
        timer.and(extra)
    }
}
impl Drop for Local {
    fn drop(&mut self) {
        let _ = self.cleanup();
    }
}
