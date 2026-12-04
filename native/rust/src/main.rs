mod adapters;
mod agent;
mod capture;
mod net;
mod options;
mod relay;
mod report;
mod runner;
mod util;
mod workload;
mod world;

use anyhow::Result;
use clap::Parser;
use options::{Cli, Commands};

fn start() -> Result<()> {
    let args: Vec<String> = std::env::args().collect();
    if let Some(name) = args.get(1) {
        if ["compare", "export", "verify"].contains(&name.as_str()) {
            return report::cli(name, &args[2..]);
        }
        if ["--help", "-h", "help"].contains(&name.as_str()) && args.len() == 2 {
            use clap::CommandFactory;
            Cli::command().after_help(concat!("Cessatio for Rust · Amberline Analytics LLC · https://github.com/AmberlineAnalytics/Cessatio/releases/tag/rust-v", env!("CARGO_PKG_VERSION"), "\n\nEvidence commands: compare PATH... [--group-settings] [--output FILE], verify PATH [--artifacts], export DIR [--out-dir DIR] [--preview-json]")).print_help()?;
            println!();
            return Ok(());
        }
    }
    match Cli::parse().command {
        Commands::List => {
            println!("Scenarios: {}", workload::SCENARIOS.join(", "));
            println!("Agent scenarios: {}", world::AGENT_SCENARIOS.join(", "));
            println!(
                "Adapters: local_pgroup, local_pid, docker, podman, qemu, firecracker, custom executable"
            );
        }
        Commands::Run(options) => runner::run(options)?,
        Commands::Doctor { runtime, live } => runner::doctor(runtime, live)?,
        Commands::Workload => workload::run()?,
        Commands::Sleeper { detached } => workload::sleeper(detached)?,
    }
    Ok(())
}
fn main() {
    if let Err(error) = start() {
        eprintln!("cessatio-rust: {error:#}");
        std::process::exit(2);
    }
}
