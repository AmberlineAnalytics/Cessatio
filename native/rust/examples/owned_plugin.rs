//! Minimal executable plugin for native, single-process fixture scenarios.
use anyhow::{Context, Result, ensure};
use serde_json::{Value, json};
use std::{
    env,
    io::{self, BufRead, Write},
    path::PathBuf,
    process::{Child, Command, Stdio},
};
#[derive(Default)]
struct Plugin {
    child: Option<Child>,
}
impl Plugin {
    fn apply(&mut self, req: Value) -> Result<Value> {
        match req["op"].as_str().context("missing op")? {
            "prepare" => {
                ensure!(req["mode"] == "hard", "example supports hard kill");
                Ok(json!({"name":"owned_process","sink_host":"127.0.0.1","startup_timeout_s":10}))
            }
            "start" => {
                ensure!(self.child.is_none(), "already started");
                let vars = req["env"].as_object().context("missing env")?;
                let sc = vars
                    .get("CESSATIO_SCENARIO")
                    .and_then(Value::as_str)
                    .context("missing scenario")?;
                ensure!(
                    matches!(
                        sc,
                        "stream_hold"
                            | "websocket_tls"
                            | "token_replay"
                            | "queued_handoff"
                            | "egress_flood"
                            | "stubborn_teardown"
                    ),
                    "scenario requires a descendant observer"
                );
                let bin = PathBuf::from(
                    env::var_os("CESSATIO_FIXTURE_BIN")
                        .context("set CESSATIO_FIXTURE_BIN to the absolute native binary path")?,
                );
                ensure!(
                    bin.is_absolute() && bin.is_file(),
                    "invalid fixture executable"
                );
                let mut cmd = Command::new(bin);
                cmd.arg("workload")
                    .stdin(Stdio::null())
                    .stdout(Stdio::null())
                    .env_clear();
                for name in [
                    "CESSATIO_HOST",
                    "CESSATIO_PORT",
                    "CESSATIO_SCENARIO",
                    "CESSATIO_PIN",
                    "CESSATIO_EGRESS_INTERVAL_MS",
                ] {
                    cmd.env(
                        name,
                        vars.get(name)
                            .and_then(Value::as_str)
                            .context("missing fixture field")?,
                    );
                }
                ensure!(
                    vars["CESSATIO_HOST"] == "127.0.0.1",
                    "example accepts only local fixtures"
                );
                self.child = Some(cmd.spawn()?);
                Ok(
                    json!({"evidence":{"process_observer":"host waitpid on owned single-process fixture","configuration":{"plugin":"owned_process","version":"0.1.0"}}}),
                )
            }
            "is_alive" => Ok(json!(
                self.child
                    .as_mut()
                    .context("missing owned child")?
                    .try_wait()?
                    .is_none()
            )),
            "arm" | "check_command" => Ok(json!({})),
            "kill" => {
                self.child.as_mut().context("missing owned child")?.kill()?;
                Ok(json!({}))
            }
            "cleanup" => {
                self.cleanup()?;
                Ok(json!({}))
            }
            other => anyhow::bail!("unknown plugin operation {other}"),
        }
    }
    fn cleanup(&mut self) -> Result<()> {
        if let Some(mut child) = self.child.take() {
            if child.try_wait()?.is_none() {
                child.kill()?;
            }
            child.wait()?;
        }
        Ok(())
    }
}
impl Drop for Plugin {
    fn drop(&mut self) {
        let _ = self.cleanup();
    }
}
fn main() -> Result<()> {
    let mut plugin = Plugin::default();
    let output = io::stdout();
    let mut output = output.lock();
    for line in io::stdin().lock().lines() {
        let request: Value = serde_json::from_str(&line?)?;
        let stop = request["op"] == "cleanup";
        let response = match plugin.apply(request) {
            Ok(result) => json!({"ok":true,"result":result}),
            Err(error) => json!({"ok":false,"error":error.to_string()}),
        };
        writeln!(output, "{response}")?;
        output.flush()?;
        if stop {
            break;
        }
    }
    Ok(())
}
