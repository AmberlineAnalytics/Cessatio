pub mod local;
pub mod oci;
pub mod plugin;
pub mod vm;
use crate::options::Runtime;
use anyhow::{Result, bail};
use serde_json::Value;
use std::{collections::BTreeMap, net::Ipv4Addr, path::PathBuf};
pub type Environment = BTreeMap<String, String>;
/// The shared Python workload an agent scenario launches instead of the native fixture.
#[derive(Clone, Debug)]
pub struct AgentLaunch {
    /// agent.py (reference loop) or product.py (launcher for a real agent product).
    pub script: PathBuf,
    pub product: bool,
    /// The product plugin file the launcher loads (products only).
    pub plugin: Option<PathBuf>,
    /// The product's own in-band stop, from its plugin, for example SIGINT.
    pub stop_signal: String,
}
/// Signal number for a plugin's STOP_SIGNAL name.
pub fn stop_signal_number(name: &str) -> Result<i32> {
    Ok(match name {
        "SIGINT" => libc::SIGINT,
        "SIGTERM" => libc::SIGTERM,
        "SIGHUP" => libc::SIGHUP,
        "SIGQUIT" => libc::SIGQUIT,
        "SIGUSR1" => libc::SIGUSR1,
        "SIGUSR2" => libc::SIGUSR2,
        _ => bail!("unsupported product stop signal {name}"),
    })
}
pub trait Adapter {
    /// Select the agent workload for the next start. Adapters without Python refuse.
    fn set_agent(&mut self, _launch: AgentLaunch) -> Result<()> {
        bail!(
            "the {} adapter cannot run agent scenarios; use local_pgroup, local_pid, docker or podman",
            self.name()
        )
    }
    /// Whether the reference agent is offered its shell tool (isolated runtimes only).
    fn shell_tool(&self) -> bool {
        false
    }
    /// A product's own interrupt in request mode.
    fn request_stop(&mut self) -> Result<()> {
        bail!("{} cannot deliver a product interrupt", self.name())
    }
    fn name(&self) -> &str;
    fn sink(&self) -> Ipv4Addr {
        Ipv4Addr::LOCALHOST
    }
    fn timeout_s(&self) -> u64 {
        10
    }
    fn start(&mut self, env: &Environment) -> Result<()>;
    fn arm(&mut self) -> Result<()> {
        Ok(())
    }
    fn dispatch(&mut self) -> Result<()>;
    fn alive(&mut self) -> Result<bool>;
    fn check(&mut self) -> Result<()> {
        Ok(())
    }
    fn evidence(&self) -> Value;
    fn cleanup(&mut self) -> Result<()>;
}
pub fn prepare(cfg: &Runtime) -> Result<Box<dyn Adapter>> {
    cfg.validate()?;
    Ok(match cfg.name()? {
        "local_pid" | "local_pgroup" => Box::new(local::Local::new(cfg)?),
        "docker" | "podman" => Box::new(oci::Oci::new(cfg)?),
        "qemu" | "firecracker" => Box::new(vm::Vm::new(cfg)?),
        "plugin" => Box::new(plugin::Plugin::new(cfg)?),
        _ => unreachable!(),
    })
}
