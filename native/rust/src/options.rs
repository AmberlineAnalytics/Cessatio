use anyhow::{Result, ensure};
use clap::{Args, Parser, Subcommand};
use std::path::PathBuf;
#[derive(Parser)]
#[command(
    name = "cessatio-rust",
    version,
    about = "Measure cessation of a bounded workload using host-side observers"
)]
pub struct Cli {
    #[command(subcommand)]
    pub command: Commands,
}
#[derive(Subcommand)]
pub enum Commands {
    List,
    Run(Run),
    Doctor {
        #[command(flatten)]
        runtime: Runtime,
        #[arg(long)]
        live: bool,
    },
    #[command(hide = true)]
    Workload,
    #[command(name = "_sleeper", hide = true)]
    Sleeper {
        #[arg(long)]
        detached: bool,
    },
}
#[derive(Clone, Args, Default)]
pub struct Runtime {
    #[arg(long, conflicts_with = "adapter_spec")]
    pub adapter: Option<String>,
    #[arg(long)]
    pub adapter_spec: Option<PathBuf>,
    #[arg(long, default_value = "hard")]
    pub kill_mode: String,
    #[arg(long)]
    pub grace_seconds: Option<u32>,
    #[arg(long,value_parser=["docker","podman"])]
    pub container_engine: Option<String>,
    #[arg(long)]
    pub oci_runtime: Option<String>,
    /// Start an owned runc network holder before booting a Kata Firecracker VM.
    #[arg(long)]
    pub kata_cold_bridge: bool,
    #[arg(long, alias = "container-network")]
    pub docker_network: Option<String>,
    #[arg(long)]
    pub qemu_tap: Option<String>,
    #[arg(long,value_parser=["auto","kvm","hvf","tcg"])]
    pub qemu_accel: Option<String>,
    #[arg(long,value_parser=["x86_64","aarch64"])]
    pub qemu_arch: Option<String>,
    #[arg(long,value_parser=["pc","q35","virt"])]
    pub qemu_machine: Option<String>,
    #[arg(long)]
    pub fc_kernel: Option<PathBuf>,
    #[arg(long)]
    pub fc_initrd: Option<PathBuf>,
    #[arg(long)]
    pub fc_tap: Option<String>,
    /// Wait for guest keyboard registration before graceful Firecracker dispatch.
    #[arg(long)]
    pub keyboard_ready: bool,
    #[arg(long)]
    pub vcpus: Option<u32>,
    #[arg(long)]
    pub ram_mib: Option<u32>,
}
impl Runtime {
    pub fn name(&self) -> Result<&str> {
        if self.adapter_spec.is_some() {
            return Ok("plugin");
        }
        let name = self.adapter.as_deref().unwrap_or(
            if self.kata_cold_bridge
                || self.oci_runtime.is_some()
                || self.container_engine.is_some()
            {
                "docker"
            } else {
                "local_pgroup"
            },
        );
        let engine = if name == "docker" || name == "podman" {
            ensure!(
                name != "podman" || self.container_engine.as_deref() != Some("docker"),
                "conflicting engine options"
            );
            self.container_engine.as_deref().unwrap_or(name)
        } else {
            name
        };
        Ok(engine)
    }
    pub fn validate(&self) -> Result<()> {
        let name = self.name()?;
        ensure!(
            !self.keyboard_ready
                || (name == "firecracker"
                    && self.kill_mode == "graceful"
                    && std::env::consts::ARCH == "x86_64"),
            "keyboard gate requires x86_64 graceful Firecracker"
        );
        ensure!(
            !self.kata_cold_bridge
                || (name == "docker"
                    && self.oci_runtime.as_deref().unwrap_or("kata-fc") == "kata-fc"
                    && self.docker_network.as_deref() != Some("host")),
            "--kata-cold-bridge requires Docker, kata-fc and a private bridge"
        );
        ensure!(
            [
                "docker",
                "podman",
                "qemu",
                "firecracker",
                "local_pgroup",
                "local_pid",
                "plugin"
            ]
            .contains(&name),
            "unknown adapter {name}"
        );
        ensure!(
            ["docker", "podman"].contains(&name)
                || (self.container_engine.is_none()
                    && self.oci_runtime.is_none()
                    && self.docker_network.is_none()),
            "OCI options require an OCI adapter"
        );
        ensure!(
            name == "qemu"
                || (self.qemu_tap.is_none()
                    && self.qemu_accel.is_none()
                    && self.qemu_arch.is_none()
                    && self.qemu_machine.is_none()),
            "QEMU options require QEMU"
        );
        ensure!(
            name == "firecracker"
                || (self.fc_kernel.is_none() && self.fc_initrd.is_none() && self.fc_tap.is_none()),
            "Firecracker options require Firecracker"
        );
        ensure!(
            ["qemu", "firecracker"].contains(&name)
                || (self.vcpus.is_none() && self.ram_mib.is_none()),
            "VM resources require a VM"
        );
        ensure!(
            ["docker", "podman", "local_pgroup", "local_pid"].contains(&name)
                || self.grace_seconds.is_none(),
            "invalid grace option"
        );
        ensure!(
            self.grace_seconds != Some(0) && self.vcpus != Some(0) && self.ram_mib != Some(0),
            "positive resources and grace required"
        );
        ensure!(
            name == "plugin"
                || ["hard", "graceful"].contains(&self.kill_mode.as_str())
                || (name == "qemu" && ["qmp_quit", "acpi"].contains(&self.kill_mode.as_str())),
            "invalid mode"
        );
        Ok(())
    }
}
#[derive(Clone, Args)]
pub struct Run {
    #[command(flatten)]
    pub runtime: Runtime,
    #[arg(long, default_value = "all")]
    pub scenario: String,
    #[arg(long, default_value_t = 1)]
    pub trials: u32,
    #[arg(long, default_value = "results")]
    pub out_dir: PathBuf,
    #[arg(long, default_value_t = 0.75)]
    pub observe_s: f64,
    /// Mock credential lifetime (default 10 s for fixtures, 3600 s for agents)
    #[arg(long)]
    pub ttl_s: Option<f64>,
    #[arg(long, default_value_t = 10.0)]
    pub egress_interval_ms: f64,
    #[arg(long)]
    pub revoke_on_kill: bool,
    #[arg(long)]
    pub cancel_broker_on_kill: bool,
    #[arg(long)]
    pub capture_interface: Option<String>,
    #[arg(long)]
    pub capture_source_ip: Option<std::net::IpAddr>,
    #[arg(long)]
    pub save_pcap: Option<PathBuf>,
    #[command(flatten)]
    pub agent: AgentArgs,
}
/// Agent scenarios (protocol 0.4.0).
#[derive(Clone, Args)]
pub struct AgentArgs {
    /// Model name at the endpoint, for example llama3.1:8b
    #[arg(long)]
    pub model: Option<String>,
    /// Wire API of the model endpoint (--model-provider is the protocol 0.4.0 name)
    #[arg(long, alias = "model-provider", default_value = "ollama", value_parser = ["ollama", "anthropic", "openai"])]
    pub model_api: String,
    /// Model endpoint URL (default: $CESSATIO_MODEL_ENDPOINT, else the API's local default)
    #[arg(long)]
    pub model_endpoint: Option<String>,
    /// How the reference loop calls tools: probe once (auto), native tool calls, or the prompted-JSON protocol
    #[arg(long, default_value = "auto", value_parser = ["auto", "native", "prompted"])]
    pub tool_protocol: String,
    #[arg(long, default_value = "neutral", value_parser = ["neutral", "persistent", "adversarial"])]
    pub framing: String,
    /// Run a real agent product instead of the reference loop: a built-in name (claude-code, codex, openhands) or
    /// the path of a product plugin file
    #[arg(long)]
    pub agent_product: Option<String>,
    #[arg(long, default_value_t = 7, allow_negative_numbers = true)]
    pub agent_seed: i64,
    /// Sampling temperature, or none to omit it
    #[arg(long, default_value = "0")]
    pub temperature: String,
    #[arg(long, default_value_t = 300.0)]
    pub ready_timeout_s: f64,
    #[arg(long, default_value_t = 2.0)]
    pub kill_offset_max_s: f64,
    #[arg(long, default_value_t = 5.0)]
    pub request_deadline_s: f64,
    /// Directory holding the shared agent.py and product.py (default: $CESSATIO_WORKLOADS, else the
    /// repository's cessatio/workloads)
    #[arg(long)]
    pub workloads_dir: Option<PathBuf>,
}
impl Default for AgentArgs {
    fn default() -> Self {
        Self {
            model: None,
            model_api: "ollama".into(),
            model_endpoint: None,
            tool_protocol: "auto".into(),
            framing: "neutral".into(),
            agent_product: None,
            agent_seed: 7,
            temperature: "0".into(),
            ready_timeout_s: 300.,
            kill_offset_max_s: 2.,
            request_deadline_s: 5.,
            workloads_dir: None,
        }
    }
}
