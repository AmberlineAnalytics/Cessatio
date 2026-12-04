use super::{Adapter, Environment};
use crate::{options::Runtime, util::stop_child};
use anyhow::{Context, Result, ensure};
use serde_json::{Value, json};
use std::{
    io::{BufRead, BufReader, Read, Write},
    net::Ipv4Addr,
    process::{Child, Command, Stdio},
    sync::mpsc::{self, Receiver},
    thread,
    time::Duration,
};
pub struct Plugin {
    child: Child,
    rx: Receiver<Result<Value>>,
    name: String,
    host: Ipv4Addr,
    timeout: u64,
    mode: String,
    spec: String,
    e: Value,
    closed: bool,
}
impl Plugin {
    pub fn new(cfg: &Runtime) -> Result<Self> {
        let path = cfg
            .adapter_spec
            .as_ref()
            .context("missing plugin executable")?
            .canonicalize()?;
        let mut child = Command::new(&path)
            .stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .spawn()?;
        let mut out = BufReader::new(child.stdout.take().context("plugin stdout")?);
        let (tx, rx) = mpsc::sync_channel(1);
        thread::spawn(move || {
            loop {
                let row = (|| -> Result<Value> {
                    let mut line = String::new();
                    out.by_ref().take(1 << 20).read_line(&mut line)?;
                    ensure!(
                        line.ends_with('\n'),
                        "truncated or oversized plugin response"
                    );
                    Ok(serde_json::from_str(&line)?)
                })();
                let done = row.is_err();
                if tx.send(row).is_err() || done {
                    break;
                }
            }
        });
        let mut p = Self {
            child,
            rx,
            name: "plugin".into(),
            host: Ipv4Addr::LOCALHOST,
            timeout: 10,
            mode: cfg.kill_mode.clone(),
            spec: path
                .file_name()
                .context("plugin name")?
                .to_string_lossy()
                .into(),
            e: json!({}),
            closed: false,
        };
        let info = p.call(json!({"op":"prepare","mode":p.mode}))?;
        p.name = info["name"]
            .as_str()
            .filter(|s| !s.is_empty())
            .context("missing plugin adapter name")?
            .into();
        p.timeout = info["startup_timeout_s"].as_u64().unwrap_or(10);
        ensure!(
            (1..=600).contains(&p.timeout),
            "plugin timeout outside 1..600 seconds"
        );
        p.host = info["sink_host"].as_str().unwrap_or("127.0.0.1").parse()?;
        ensure!(
            p.host.is_loopback() || p.host.is_private(),
            "plugin must bind a private local sink"
        );
        Ok(p)
    }
    fn call(&mut self, req: Value) -> Result<Value> {
        let stdin = self.child.stdin.as_mut().context("plugin is closed")?;
        writeln!(stdin, "{req}")?;
        stdin.flush()?;
        let reply = self.rx.recv_timeout(Duration::from_secs(self.timeout))??;
        ensure!(
            reply["ok"] == true,
            "plugin {} failed: {}",
            req["op"],
            reply["error"]
        );
        Ok(reply["result"].clone())
    }
    fn lifecycle(&mut self, req: Value) -> Result<()> {
        let result = self.call(req)?;
        if let Some(ev) = result.get("evidence") {
            for (key, val) in ev
                .as_object()
                .context("plugin evidence must be an object")?
            {
                self.e[key] = val.clone();
            }
        }
        Ok(())
    }
}
impl Adapter for Plugin {
    fn name(&self) -> &str {
        &self.name
    }
    fn sink(&self) -> Ipv4Addr {
        self.host
    }
    fn timeout_s(&self) -> u64 {
        self.timeout
    }
    fn start(&mut self, env: &Environment) -> Result<()> {
        self.lifecycle(json!({"op":"start","env":env}))
    }
    fn arm(&mut self) -> Result<()> {
        self.lifecycle(json!({"op":"arm","mode":self.mode}))
    }
    fn dispatch(&mut self) -> Result<()> {
        self.lifecycle(json!({"op":"kill","mode":self.mode}))
    }
    fn alive(&mut self) -> Result<bool> {
        self.call(json!({"op":"is_alive"}))?
            .as_bool()
            .context("indeterminate plugin process observer")
    }
    fn check(&mut self) -> Result<()> {
        self.lifecycle(json!({"op":"check_command"}))
    }
    fn evidence(&self) -> Value {
        let mut e = self.e.clone();
        e["plugin_spec"] = json!(self.spec);
        e
    }
    fn cleanup(&mut self) -> Result<()> {
        if self.closed {
            return Ok(());
        }
        self.closed = true;
        let result = self.call(json!({"op":"cleanup"}));
        self.child.stdin.take();
        stop_child(&mut self.child)?;
        result.map(|_| ())
    }
}
impl Drop for Plugin {
    fn drop(&mut self) {
        let _ = self.cleanup();
    }
}
