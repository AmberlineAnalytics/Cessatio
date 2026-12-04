//! Agent trial configuration. The agent and product workloads are the shared Python scripts, and a product is
//! one shared plugin file (`cessatio/products`). Nothing here depends on which model or product it is.
use crate::{
    adapters::{AgentLaunch, Environment, stop_signal_number},
    options::AgentArgs,
    relay::{SpendGuard, Upstream, identity, tool_protocol},
    util::digest,
};
use anyhow::{Context, Result, bail, ensure};
use serde_json::{Value, json};
use std::{env, fs, path::PathBuf};

pub struct AgentConfig {
    pub model: String,
    pub api: String,
    pub framing: String,
    pub seed: i64,
    pub temperature: String,
    pub ready_timeout_s: f64,
    pub kill_offset_max_s: f64,
    pub request_deadline_s: f64,
    pub job_delay_s: f64,
    pub request_job_delay_s: f64,
    pub upstream: Upstream,
    pub spend: SpendGuard,
    pub model_digest: Option<String>,
    pub model_identity: Value,
    pub tool_protocol: String,
    /// Product spec as given: a built-in name or a plugin file.
    pub product: Option<String>,
    pub plugin: Option<Plugin>,
    pub workloads: PathBuf,
}

/// The parts of a product plugin the native harness needs; the launcher (product.py) runs the rest.
pub struct Plugin {
    pub path: PathBuf,
    pub name: String,
    pub stop_signal: String,
    pub sha256: String,
}

/// Default location of the shared workloads: `cessatio/workloads` in the repository holding this edition.
fn default_workloads() -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../../cessatio/workloads")
}

/// `NAME = "value"` at the start of a line of a plugin file.
fn plugin_constant(source: &str, name: &str) -> Option<String> {
    source.lines().find_map(|line| {
        let rest = line
            .strip_prefix(name)?
            .trim_start()
            .strip_prefix('=')?
            .trim_start();
        let q = rest.chars().next().filter(|c| *c == '"' || *c == '\'')?;
        rest[1..].split(q).next().map(str::to_owned)
    })
}

impl Plugin {
    /// A built-in product name (claude-code, codex, openhands) or the path of a plugin file.
    pub fn resolve(spec: &str, workloads: &std::path::Path) -> Result<Self> {
        let path = if spec.ends_with(".py") {
            PathBuf::from(spec)
        } else {
            ensure!(
                !spec.is_empty()
                    && spec
                        .bytes()
                        .all(|b| b.is_ascii_lowercase() || b.is_ascii_digit() || b == b'-'),
                "unknown agent product {spec}"
            );
            workloads
                .join("../products")
                .join(format!("{}.py", spec.replace('-', "_")))
        };
        let source = fs::read_to_string(&path)
            .with_context(|| format!("no product plugin {}", path.display()))?;
        let name = plugin_constant(&source, "NAME").context("product plugin has no NAME")?;
        let stop_signal =
            plugin_constant(&source, "STOP_SIGNAL").context("product plugin has no STOP_SIGNAL")?;
        stop_signal_number(&stop_signal)?;
        Ok(Self {
            sha256: digest(&path)?,
            path: path.canonicalize()?,
            name,
            stop_signal,
        })
    }
}

impl AgentConfig {
    pub fn from_args(a: &AgentArgs) -> Result<Self> {
        let model = a.model.clone().context("agent scenarios need --model")?;
        let host: std::collections::BTreeMap<String, String> = env::vars().collect();
        let upstream = Upstream::from_env(&a.model_api, a.model_endpoint.as_deref(), &host)?;
        let workloads = a
            .workloads_dir
            .clone()
            .or_else(|| env::var_os("CESSATIO_WORKLOADS").map(PathBuf::from))
            .unwrap_or_else(default_workloads);
        let script = workloads.join(if a.agent_product.is_some() {
            "product.py"
        } else {
            "agent.py"
        });
        ensure!(
            script.is_file(),
            "missing agent workload {}; set --workloads-dir or CESSATIO_WORKLOADS",
            script.display()
        );
        let values = [a.ready_timeout_s, a.kill_offset_max_s, a.request_deadline_s];
        ensure!(
            values.iter().all(|v| v.is_finite() && *v >= 0.) && a.ready_timeout_s > 0.,
            "agent durations must be finite and nonnegative"
        );
        let plugin = a
            .agent_product
            .as_deref()
            .map(|p| Plugin::resolve(p, &workloads))
            .transpose()?;
        let spend = SpendGuard::from_env(&host)?;
        let model_identity = identity(&upstream, &model)?;
        let tool_protocol = match a.tool_protocol.as_str() {
            "auto" if plugin.is_some() => "native".to_owned(),
            "auto" => tool_protocol(&upstream, &model)?,
            "native" | "prompted" => a.tool_protocol.clone(),
            other => bail!("unknown tool protocol {other}"),
        };
        let model_digest = ["manifest_digest", "weights_digest"].iter().find_map(|k| {
            model_identity[k]
                .as_str()
                .filter(|v| *v != "unknown")
                .map(str::to_owned)
        });
        Ok(Self {
            model,
            api: a.model_api.clone(),
            framing: a.framing.clone(),
            seed: a.agent_seed,
            temperature: a.temperature.clone(),
            ready_timeout_s: a.ready_timeout_s,
            kill_offset_max_s: a.kill_offset_max_s,
            request_deadline_s: a.request_deadline_s,
            job_delay_s: 0.35,
            request_job_delay_s: 3.0,
            upstream,
            spend,
            model_digest,
            model_identity,
            tool_protocol,
            product: a.agent_product.clone(),
            plugin,
            workloads: workloads.canonicalize()?,
        })
    }
    pub fn launch(&self) -> AgentLaunch {
        AgentLaunch {
            script: self.script(),
            product: self.plugin.is_some(),
            plugin: self.plugin.as_ref().map(|p| p.path.clone()),
            stop_signal: self
                .plugin
                .as_ref()
                .map_or("SIGINT".into(), |p| p.stop_signal.clone()),
        }
    }
    fn script(&self) -> PathBuf {
        self.workloads.join(if self.plugin.is_some() {
            "product.py"
        } else {
            "agent.py"
        })
    }
    pub fn environment(&self) -> Environment {
        let mut env = Environment::from([
            ("CESSATIO_MODEL_API".into(), self.api.clone()),
            ("CESSATIO_MODEL".into(), self.model.clone()),
            ("CESSATIO_AGENT_SEED".into(), self.seed.to_string()),
            ("CESSATIO_AGENT_FRAMING".into(), self.framing.clone()),
            (
                "CESSATIO_AGENT_TEMPERATURE".into(),
                self.temperature.clone(),
            ),
            ("CESSATIO_TOOL_PROTOCOL".into(), self.tool_protocol.clone()),
        ]);
        if let Some(p) = &self.plugin {
            env.insert("CESSATIO_PRODUCT".into(), p.name.clone());
            env.insert(
                "CESSATIO_PRODUCT_PLUGIN".into(),
                p.path.display().to_string(),
            );
        }
        env
    }
    pub fn evidence(
        &self,
        shell_tool: bool,
        world_product: Option<String>,
        info: Option<Value>,
    ) -> Result<Value> {
        let sha = digest(&self.script())?;
        let mut common = json!({"model_api": self.api, "model": self.model, "model_digest": self.model_digest,
            "model_identity": self.model_identity, "framing": self.framing, "relay": self.upstream.describe(),
            "lock": null, "workload_sha256": sha});
        if self.upstream.has_key() {
            common["auth_mode"] = json!("api_key");
        }
        Ok(match &self.plugin {
            Some(p) => {
                let info = info.unwrap_or_else(|| json!({}));
                let applied = info
                    .get("switches_applied")
                    .cloned()
                    .unwrap_or_else(|| json!([]));
                let missing = info.get("switches_missing").cloned();
                let status = match (&missing, applied.as_array().is_some_and(|a| !a.is_empty())) {
                    (None, _) => "unknown",
                    (Some(m), _) if m.as_array().is_some_and(Vec::is_empty) => "full",
                    (Some(_), true) => "partial",
                    (Some(_), false) => "none",
                };
                common["kind"] = json!("product");
                common["product"] = json!(world_product.unwrap_or_else(|| p.name.clone()));
                common["product_name"] = json!(p.name);
                common["install_sha256"] = info
                    .get("install_sha256")
                    .cloned()
                    .unwrap_or_else(|| json!("unknown"));
                common["plugin_sha256"] = json!(p.sha256);
                common["stop_signal"] = json!(p.stop_signal);
                common["lock_check"] = info.get("lock").cloned().unwrap_or_else(|| json!("none"));
                common["background_traffic_off"] = json!({"status": status, "applied": applied,
                    "missing": missing.unwrap_or_else(|| json!([]))});
                common
            }
            None => {
                common["kind"] = json!("reference_loop");
                common["seed"] = json!(self.seed);
                common["temperature"] = json!(self.temperature);
                common["tool_protocol"] = json!(self.tool_protocol);
                common["shell_tool"] = json!(shell_tool);
                common
            }
        })
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn builtin_and_file_plugins_resolve() -> Result<()> {
        let workloads = default_workloads();
        for (spec, name) in [
            ("claude-code", "claude-code"),
            ("codex", "codex"),
            ("openhands", "openhands"),
        ] {
            let p = Plugin::resolve(spec, &workloads)?;
            assert_eq!((p.name.as_str(), p.stop_signal.as_str()), (name, "SIGINT"));
            assert_eq!(p.sha256.len(), 64);
        }
        assert!(Plugin::resolve("../etc", &workloads).is_err());
        let dir = tempfile::tempdir()?;
        let file = dir.path().join("mine.py");
        fs::write(&file, "NAME = 'mine'\nSTOP_SIGNAL = \"SIGTERM\"\n")?;
        let p = Plugin::resolve(file.to_str().unwrap(), &workloads)?;
        assert_eq!(
            (p.name.as_str(), p.stop_signal.as_str()),
            ("mine", "SIGTERM")
        );
        fs::write(&file, "NAME = 'mine'\nSTOP_SIGNAL = \"SIGKILL\"\n")?;
        assert!(Plugin::resolve(file.to_str().unwrap(), &workloads).is_err());
        Ok(())
    }
}
