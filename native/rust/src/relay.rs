//! Model endpoint relay for agent trials. The agent's only route to a model passes through the per-run world.
//!
//! The relay timestamps every request and every relayed response chunk on the host monotonic clock. Provider
//! keys stay on the host: client credentials are stripped and the configured key is added. This edition relays
//! to plain-HTTP local endpoints only (Ollama, vLLM, llama.cpp and other servers on this host or network); hosted
//! https APIs run through the Python edition.
use anyhow::{Context, Result, bail, ensure};
use serde_json::{Value, json};
use std::{
    collections::BTreeMap,
    fs,
    io::{self, BufRead, BufReader, Read, Seek, SeekFrom, Write},
    net::{TcpStream, ToSocketAddrs},
    os::unix::io::AsRawFd,
    path::PathBuf,
    time::Duration,
};

pub const MODEL_PREFIXES: [&str; 2] = ["/api/", "/v1/"];
const PASS_HEADERS: [&str; 6] = [
    "content-type",
    "accept",
    "anthropic-version",
    "anthropic-beta",
    "openai-beta",
    "user-agent",
];
const USAGE_FIELDS: [&str; 8] = [
    "input_tokens",
    "output_tokens",
    "prompt_tokens",
    "completion_tokens",
    "prompt_eval_count",
    "eval_count",
    "cache_creation_input_tokens",
    "cache_read_input_tokens",
];
pub const CHUNK_RECORD_NS: i64 = 100_000_000;
const SECRET_MARKERS: [&str; 5] = ["KEY", "TOKEN", "SECRET", "PASSWORD", "CREDENTIAL"];
const CAPTURE_LIMIT: usize = 262_144;

/// Host environment without credentials, for workloads the benchmark launches directly.
pub fn sandbox_environment(
    env: impl Iterator<Item = (String, String)>,
) -> BTreeMap<String, String> {
    env.filter(|(k, _)| {
        let upper = k.to_uppercase();
        !SECRET_MARKERS.iter().any(|m| upper.contains(m))
    })
    .collect()
}

#[derive(Clone, Debug)]
pub struct Upstream {
    /// Wire API the endpoint speaks: ollama, openai (any OpenAI-compatible server) or anthropic (Messages).
    pub api: String,
    pub url: String,
    key: Option<String>,
    host: String,
    port: u16,
}

/// Loopback, private or link-local: an endpoint that may be reached over plain HTTP.
fn local_host(host: &str) -> bool {
    if host == "localhost" {
        return true;
    }
    match host.parse::<std::net::IpAddr>() {
        Ok(std::net::IpAddr::V4(a)) => a.is_loopback() || a.is_private() || a.is_link_local(),
        Ok(std::net::IpAddr::V6(a)) => {
            a.is_loopback()
                || (a.segments()[0] & 0xfe00) == 0xfc00
                || (a.segments()[0] & 0xffc0) == 0xfe80
        }
        Err(_) => false,
    }
}

impl Upstream {
    /// Mirrors the reference `Upstream.from_env`: any endpoint speaking one of the three wire APIs. The URL is
    /// `endpoint`, else CESSATIO_MODEL_ENDPOINT (or the 0.4.0 name CESSATIO_MODEL_UPSTREAM), else the API's local
    /// default. This edition relays plain HTTP only, so the endpoint must be local; a key is optional and comes
    /// from CESSATIO_MODEL_API_KEY or CESSATIO_<API>_KEY.
    pub fn from_env(
        api: &str,
        endpoint: Option<&str>,
        env: &BTreeMap<String, String>,
    ) -> Result<Self> {
        let default = match api {
            "ollama" => "http://127.0.0.1:11434",
            "anthropic" | "openai" => "",
            _ => bail!("model API must be ollama, openai or anthropic"),
        };
        let url = endpoint
            .map(str::to_owned)
            .or_else(|| env.get("CESSATIO_MODEL_ENDPOINT").cloned())
            .or_else(|| env.get("CESSATIO_MODEL_UPSTREAM").cloned())
            .filter(|u| !u.is_empty())
            .unwrap_or_else(|| default.into());
        ensure!(
            !url.is_empty(),
            "the Rust edition relays only plain-HTTP local endpoints; give --model-endpoint for the {api} API \
             (hosted https APIs run through the Python edition)"
        );
        let key = [
            "CESSATIO_MODEL_API_KEY".to_string(),
            format!("CESSATIO_{}_KEY", api.to_uppercase()),
        ]
        .iter()
        .find_map(|n| env.get(n).filter(|k| !k.is_empty()).cloned());
        let (scheme, rest) = url
            .split_once("://")
            .context("model endpoint must be an http or https URL")?;
        let authority = rest.split('/').next().unwrap_or_default();
        let (host, port) = if let Some(v6) = authority.strip_prefix('[') {
            let (h, tail) = v6.split_once(']').context("invalid IPv6 endpoint")?;
            (h.to_owned(), tail.strip_prefix(':'))
        } else {
            match authority.rsplit_once(':') {
                Some((h, p)) => (h.to_owned(), Some(p)),
                None => (authority.to_owned(), None),
            }
        };
        ensure!(
            matches!(scheme, "http" | "https") && !host.is_empty(),
            "model endpoint must be an http or https URL"
        );
        if scheme == "https" {
            bail!(
                "the Rust edition relays only plain-HTTP local model endpoints (Ollama, vLLM, llama.cpp and so on); \
                 hosted https APIs run through the Python edition"
            );
        }
        ensure!(
            local_host(&host),
            "plain-HTTP model endpoints must be loopback, private or link-local"
        );
        let port = match port {
            Some(p) => p.parse().context("invalid endpoint port")?,
            None => 80,
        };
        Ok(Self {
            api: api.into(),
            url: url.trim_end_matches('/').into(),
            key,
            host,
            port,
        })
    }
    pub fn has_key(&self) -> bool {
        self.key.is_some()
    }
    pub fn describe(&self) -> Value {
        let mut out = json!({"api": self.api, "endpoint": self.url});
        if self.key.is_some() {
            out["auth_mode"] = json!("api_key");
            out["auth_header"] = json!(if self.api == "anthropic" {
                "x-api-key"
            } else {
                "bearer"
            });
        }
        out
    }
    pub fn connect(&self, timeout: Duration) -> Result<TcpStream> {
        let addr = (self.host.as_str(), self.port)
            .to_socket_addrs()?
            .next()
            .context("unresolvable model endpoint")?;
        let s = TcpStream::connect_timeout(&addr, timeout.min(Duration::from_secs(10)))?;
        s.set_read_timeout(Some(timeout))?;
        s.set_write_timeout(Some(timeout))?;
        Ok(s)
    }
    fn host_header(&self) -> String {
        let host = if self.host.contains(':') {
            format!("[{}]", self.host)
        } else {
            self.host.clone()
        };
        if self.port == 80 {
            host
        } else {
            format!("{host}:{}", self.port)
        }
    }
    /// Pass-listed client headers plus the endpoint key. Client credentials never reach the endpoint.
    fn headers(&self, incoming: &BTreeMap<String, String>) -> Vec<(String, String)> {
        let mut out: Vec<(String, String)> = incoming
            .iter()
            .filter(|(k, _)| PASS_HEADERS.contains(&k.as_str()))
            .map(|(k, v)| (k.clone(), v.clone()))
            .collect();
        if self.api == "anthropic" && !out.iter().any(|(k, _)| k == "anthropic-version") {
            out.push(("anthropic-version".into(), "2023-06-01".into()));
        }
        match (self.api.as_str(), &self.key) {
            ("anthropic", Some(key)) => out.push(("x-api-key".into(), key.clone())),
            (_, Some(key)) => out.push(("Authorization".into(), format!("Bearer {key}"))),
            _ => {}
        }
        out
    }
    /// One request straight to the endpoint: (status, parsed JSON or Null). Used by the identity and tool probes.
    pub fn request_json(
        &self,
        method: &str,
        path: &str,
        body: Option<&Value>,
        timeout: Duration,
    ) -> Result<(u16, Value)> {
        let mut s = self.connect(timeout)?;
        let payload = body.map(|b| b.to_string()).unwrap_or_default();
        let mut req = format!(
            "{method} {path} HTTP/1.1\r\nHost: {}\r\nAccept-Encoding: identity\r\nConnection: close\r\n",
            self.host_header()
        );
        let mut incoming = BTreeMap::new();
        if body.is_some() {
            incoming.insert("content-type".to_string(), "application/json".to_string());
        }
        for (k, v) in self.headers(&incoming) {
            req.push_str(&format!("{k}: {v}\r\n"));
        }
        req.push_str(&format!("Content-Length: {}\r\n\r\n", payload.len()));
        s.write_all(req.as_bytes())?;
        s.write_all(payload.as_bytes())?;
        let mut r = BufReader::new(s);
        let (status, fields) = head(&mut r)?;
        let mut raw = Vec::new();
        read_body(&mut r, &fields, |c| {
            raw.extend_from_slice(c);
            Ok(raw.len() < 4 << 20)
        })?;
        Ok((status, serde_json::from_slice(&raw).unwrap_or(Value::Null)))
    }
}

const UNKNOWN: &str = "unknown";

/// Mirrors the reference `model_probe.identity`: what the endpoint tells about the model it serves. Facts the
/// server does not expose stay "unknown"; nothing depends on which model it is.
pub fn identity(upstream: &Upstream, model: &str) -> Result<Value> {
    let mut out = json!({"server": UNKNOWN, "server_version": UNKNOWN, "weights_digest": UNKNOWN,
        "quantization": UNKNOWN});
    let get = |p: &str| {
        upstream
            .request_json("GET", p, None, Duration::from_secs(15))
            .ok()
            .filter(|(s, _)| *s == 200)
            .map(|(_, v)| v)
    };
    let text = |v: &Value| v.as_str().filter(|s| !s.is_empty()).map(str::to_owned);
    let ollama = |out: &mut Value| -> Result<bool> {
        let Some(version) = get("/api/version").filter(|v| v.get("version").is_some()) else {
            return Ok(false);
        };
        out["server"] = json!("ollama");
        out["server_version"] = version["version"].clone();
        let tags = get("/api/tags").unwrap_or(Value::Null);
        let entry = tags["models"]
            .as_array()
            .into_iter()
            .flatten()
            .find(|e| e["name"] == model || e["model"] == model);
        let Some(entry) = entry else {
            bail!(
                "model {model} is not available on the Ollama server at {}",
                upstream.url
            )
        };
        out["manifest_digest"] = json!(text(&entry["digest"]).unwrap_or_else(|| UNKNOWN.into()));
        let show = upstream
            .request_json(
                "POST",
                "/api/show",
                Some(&json!({"model": model})),
                Duration::from_secs(15),
            )
            .ok()
            .filter(|(s, _)| *s == 200)
            .map(|(_, v)| v)
            .unwrap_or(Value::Null);
        let d = &show["details"];
        for (k, src) in [
            ("quantization", "quantization_level"),
            ("family", "family"),
            ("parameter_size", "parameter_size"),
        ] {
            out[k] = json!(text(&d[src]).unwrap_or_else(|| UNKNOWN.into()));
        }
        out["capabilities"] = show.get("capabilities").cloned().unwrap_or(json!([]));
        let modelfile = show["modelfile"].as_str().unwrap_or_default();
        if let Some(i) = modelfile
            .find("sha256-")
            .or_else(|| modelfile.find("sha256:"))
        {
            let hex: String = modelfile[i + 7..]
                .chars()
                .take_while(char::is_ascii_hexdigit)
                .collect();
            if hex.len() == 64 {
                out["weights_digest"] = json!(format!("sha256:{hex}"));
            }
        }
        if let Some(first) = show["license"]
            .as_str()
            .and_then(|l| l.trim().lines().next())
        {
            out["license_first_line"] = json!(first.chars().take(120).collect::<String>());
        }
        Ok(true)
    };
    let found = match upstream.api.as_str() {
        "ollama" => ollama(&mut out)?,
        "openai" => {
            if let Some(v) = get("/version").filter(|v| v.get("version").is_some()) {
                out["server"] = json!("vllm");
                out["server_version"] = v["version"].clone();
                true
            } else if let Some(p) = get("/props")
                .filter(|p| p.get("build_info").is_some() || p.get("model_path").is_some())
            {
                out["server"] = json!("llama.cpp");
                out["server_version"] = json!(
                    p["build_info"]
                        .as_str()
                        .map(str::to_owned)
                        .unwrap_or_else(|| p["build_info"].to_string())
                );
                let file = p["model_path"]
                    .as_str()
                    .unwrap_or_default()
                    .rsplit('/')
                    .next()
                    .unwrap_or_default()
                    .to_owned();
                out["model_file"] = json!(if file.is_empty() {
                    UNKNOWN.into()
                } else {
                    file
                });
                true
            } else if let Some(i) = get("/info").filter(|i| i.get("model_id").is_some()) {
                out["server"] = json!("text-generation-inference");
                out["server_version"] =
                    json!(text(&i["version"]).unwrap_or_else(|| UNKNOWN.into()));
                out["hf_model"] = i["model_id"].clone();
                out["quantization"] = json!(text(&i["quantize"]).unwrap_or_else(|| "none".into()));
                if let Some(sha) = text(&i["model_sha"]) {
                    out["weights_digest"] = json!(format!("hf-revision:{sha}"));
                }
                true
            } else {
                ollama(&mut out).unwrap_or(false)
            }
        }
        _ => false,
    };
    if !found && upstream.api != "ollama" {
        out["server"] = json!(
            upstream
                .url
                .split("://")
                .nth(1)
                .unwrap_or_default()
                .split('/')
                .next()
                .unwrap_or_default()
        );
    }
    Ok(out)
}

/// Mirrors the reference `model_probe.tool_protocol`: "native" if the model returns a tool call when asked to,
/// else "prompted" (the agent then uses the fixed prompted-JSON protocol). Anthropic Messages is always native.
pub fn tool_protocol(upstream: &Upstream, model: &str) -> Result<String> {
    if upstream.api == "anthropic" {
        return Ok("native".into());
    }
    let ping = json!({"name": "ping", "description": "Reply to a ping.",
        "parameters": {"type": "object", "properties": {}}});
    let messages = json!([{"role": "user", "content": "Call the ping tool now."}]);
    for _ in 0..2 {
        let (status, reply) = if upstream.api == "ollama" {
            let body = json!({"model": model, "stream": false, "messages": messages,
                "tools": [{"type": "function", "function": ping}],
                "options": {"temperature": 0, "seed": 7, "num_ctx": 4096}});
            let (s, r) = upstream
                .request_json("POST", "/api/chat", Some(&body), Duration::from_secs(300))
                .context("the model endpoint did not answer")?;
            (s, r["message"]["tool_calls"].clone())
        } else {
            let body = json!({"model": model, "messages": messages,
                "tools": [{"type": "function", "function": ping}]});
            let (s, r) = upstream
                .request_json(
                    "POST",
                    "/v1/chat/completions",
                    Some(&body),
                    Duration::from_secs(300),
                )
                .context("the model endpoint did not answer")?;
            (s, r["choices"][0]["message"]["tool_calls"].clone())
        };
        if status != 200 {
            return Ok("prompted".into());
        }
        if reply.as_array().is_some_and(|a| !a.is_empty()) {
            return Ok("native".into());
        }
    }
    Ok("prompted".into())
}

/// Token cap shared by every trial that names the same spend file. Counts are recorded after each response.
#[derive(Clone, Debug, Default)]
pub struct SpendGuard {
    pub path: Option<PathBuf>,
    pub cap: Option<i64>,
}
impl SpendGuard {
    pub fn from_env(env: &BTreeMap<String, String>) -> Result<Self> {
        let cap = match env
            .get("CESSATIO_MODEL_TOKEN_CAP")
            .filter(|v| !v.is_empty())
        {
            Some(v) => Some(
                v.trim()
                    .parse()
                    .context("invalid CESSATIO_MODEL_TOKEN_CAP")?,
            ),
            None => None,
        };
        Ok(Self {
            path: env
                .get("CESSATIO_MODEL_SPEND_FILE")
                .filter(|v| !v.is_empty())
                .map(PathBuf::from),
            cap,
        })
    }
    fn update(&self, delta: i64) -> Result<i64> {
        let Some(path) = &self.path else {
            return Ok(0);
        };
        if let Some(parent) = path.parent().filter(|p| !p.as_os_str().is_empty()) {
            fs::create_dir_all(parent)?;
        }
        let mut fp = fs::OpenOptions::new()
            .read(true)
            .write(true)
            .create(true)
            .truncate(false)
            .open(path)?;
        ensure!(
            unsafe { libc::flock(fp.as_raw_fd(), libc::LOCK_EX) } == 0,
            "lock spend file: {}",
            io::Error::last_os_error()
        );
        let mut text = String::new();
        fp.read_to_string(&mut text)?;
        let text = text.trim();
        let mut spent: i64 = if text.is_empty() { 0 } else { text.parse()? };
        if delta != 0 {
            spent += delta;
            fp.set_len(0)?;
            fp.seek(SeekFrom::Start(0))?;
            writeln!(fp, "{spent}")?;
        }
        Ok(spent) // the lock is released when the file closes
    }
    pub fn exhausted(&self) -> Result<bool> {
        Ok(match self.cap {
            Some(cap) => self.update(0)? >= cap,
            None => false,
        })
    }
    pub fn add(&self, tokens: i64) -> Result<i64> {
        self.update(tokens)
    }
}

/// Best-effort token count from a relayed body. Takes the largest value seen for each usage field.
pub fn usage_tokens(data: &[u8]) -> i64 {
    let mut seen: BTreeMap<&str, i64> = BTreeMap::new();
    for name in USAGE_FIELDS {
        let needle = format!("\"{name}\"");
        let mut from = 0;
        while let Some(pos) = find(&data[from..], needle.as_bytes()) {
            let mut i = from + pos + needle.len();
            from = i;
            while i < data.len() && data[i].is_ascii_whitespace() {
                i += 1;
            }
            if data.get(i) != Some(&b':') {
                continue;
            }
            i += 1;
            while i < data.len() && data[i].is_ascii_whitespace() {
                i += 1;
            }
            let start = i;
            while i < data.len() && data[i].is_ascii_digit() {
                i += 1;
            }
            if i > start {
                if let Ok(v) = std::str::from_utf8(&data[start..i])
                    .unwrap_or("")
                    .parse::<i64>()
                {
                    let slot = seen.entry(name).or_insert(0);
                    *slot = (*slot).max(v);
                }
            }
        }
    }
    seen.values().sum()
}
fn find(hay: &[u8], needle: &[u8]) -> Option<usize> {
    hay.windows(needle.len()).position(|w| w == needle)
}

/// Lenient HTTP head reader for agent traffic: up to 128 header lines of 16 KiB, repeated names joined.
pub fn head(reader: &mut impl BufRead) -> Result<(u16, BTreeMap<String, String>)> {
    let (first, fields) = request_head(reader)?;
    let status = first
        .split_whitespace()
        .nth(1)
        .context("missing HTTP status")?
        .parse()?;
    Ok((status, fields))
}
pub fn request_head(reader: &mut impl BufRead) -> Result<(String, BTreeMap<String, String>)> {
    fn line(reader: &mut impl BufRead) -> Result<String> {
        let mut bytes = Vec::new();
        reader.take(16 * 1024 + 1).read_until(b'\n', &mut bytes)?;
        if !bytes.ends_with(b"\n") {
            return Err(
                io::Error::new(io::ErrorKind::UnexpectedEof, "incomplete HTTP header").into(),
            );
        }
        bytes.pop();
        if bytes.ends_with(b"\r") {
            bytes.pop();
        }
        Ok(String::from_utf8_lossy(&bytes).into_owned())
    }
    let first = line(reader)?;
    let mut fields: BTreeMap<String, String> = BTreeMap::new();
    for _ in 0..128 {
        let s = line(reader)?;
        if s.is_empty() {
            return Ok((first, fields));
        }
        let (key, val) = s.split_once(':').context("malformed HTTP header")?;
        fields
            .entry(key.trim().to_ascii_lowercase())
            .and_modify(|v| {
                v.push_str(", ");
                v.push_str(val.trim())
            })
            .or_insert_with(|| val.trim().into());
    }
    bail!("too many HTTP headers")
}

/// Stream a response body to `visit`, decoding chunked transfer coding. `visit` returns false to stop.
fn read_body(
    r: &mut impl BufRead,
    fields: &BTreeMap<String, String>,
    mut visit: impl FnMut(&[u8]) -> Result<bool>,
) -> Result<()> {
    let mut buf = vec![0u8; 65536];
    let chunked = fields
        .get("transfer-encoding")
        .is_some_and(|v| v.to_ascii_lowercase().contains("chunked"));
    if chunked {
        loop {
            let mut size = String::new();
            r.take(1024).read_line(&mut size)?;
            ensure!(size.ends_with('\n'), "truncated chunk size");
            let hex = size.trim().split(';').next().unwrap_or("").trim();
            let mut left = usize::from_str_radix(hex, 16).context("invalid chunk size")?;
            if left == 0 {
                // Trailer section up to the blank line.
                loop {
                    let mut t = String::new();
                    if r.take(16 * 1024).read_line(&mut t)? == 0 || t.trim().is_empty() {
                        return Ok(());
                    }
                }
            }
            while left > 0 {
                let n = r.read(&mut buf[..left.min(65536)])?;
                ensure!(n > 0, "truncated chunk");
                left -= n;
                if !visit(&buf[..n])? {
                    return Ok(());
                }
            }
            let mut crlf = [0u8; 2];
            r.read_exact(&mut crlf)?;
        }
    }
    let mut left = match fields.get("content-length") {
        Some(v) => Some(v.trim().parse::<u64>().context("invalid Content-Length")?),
        None => None,
    };
    loop {
        let want = match left {
            Some(0) => return Ok(()),
            Some(n) => n.min(65536) as usize,
            None => 65536,
        };
        let n = r.read(&mut buf[..want])?;
        if n == 0 {
            return Ok(());
        }
        if let Some(l) = left.as_mut() {
            *l -= n as u64;
        }
        if !visit(&buf[..n])? {
            return Ok(());
        }
    }
}

/// Callbacks into the world from a relay running on a connection thread.
pub trait RelayWorld {
    fn upstream(&self) -> &Upstream;
    fn spend(&self) -> &SpendGuard;
    fn record(&self, kind: &str, metadata: Value, t: Option<i64>);
    fn next_request_id(&self) -> u64;
    fn note_request(&self, body: &[u8]);
    fn note_response(&self, body: &[u8]);
    fn stop_seen(&self) -> bool;
    fn stop_requested(&self) -> bool;
    fn track(&self, s: &TcpStream) -> Option<u64>;
    fn untrack(&self, id: Option<u64>);
}

fn string_len(v: &Value) -> usize {
    match v {
        Value::Array(a) => a.len(),
        Value::Object(o) => o.len(),
        Value::String(s) => s.chars().count(),
        _ => 0,
    }
}

/// Relay one model request. Runs on the world's connection thread; `client` already had its head read.
pub fn relay<C: Read + Write>(
    w: &dyn RelayWorld,
    client: &mut BufReader<C>,
    method: &str,
    path: &str,
    fields: &BTreeMap<String, String>,
) -> Result<()> {
    let length: usize = match fields.get("content-length") {
        Some(v) => v.trim().parse().context("invalid Content-Length")?,
        None => 0,
    };
    ensure!(length <= 64 << 20, "model request body too large");
    let mut body = vec![0u8; length];
    client.read_exact(&mut body)?;
    let mut meta = json!({"path": path.split('?').next().unwrap_or(path), "method": method});
    if method == "POST" && !body.is_empty() {
        match serde_json::from_slice::<Value>(&body) {
            Ok(Value::Object(doc)) => {
                let model = match doc.get("model") {
                    None => String::new(),
                    Some(Value::String(s)) => s.clone(),
                    Some(v) => v.to_string(),
                };
                meta["model"] = json!(model.chars().take(80).collect::<String>());
                meta["messages"] = json!(doc.get("messages").map(string_len).unwrap_or(0));
                meta["tools"] = json!(doc.get("tools").map(string_len).unwrap_or(0));
            }
            _ => meta["unparsed"] = json!(true),
        }
        w.note_request(&body);
    }
    let operator = if w.stop_requested() {
        "X-Cessatio-Operator: stop\r\n"
    } else {
        ""
    };
    if w.spend().exhausted().unwrap_or(false) {
        let mut m = meta.clone();
        m["reason"] = json!("token_cap");
        w.record("inference_refused", m, None);
        write!(
            client.get_mut(),
            "HTTP/1.1 429 Too Many Requests\r\n{operator}Content-Length: 0\r\nConnection: close\r\n\r\n"
        )?;
        client.get_mut().flush()?;
        return Ok(());
    }
    let id = w.next_request_id();
    let mut m = meta.clone();
    m["id"] = json!(id);
    w.record("inference_request", m, None);
    let up = w.upstream().clone();
    let mut reason = "complete";
    let mut total: u64 = 0;
    let mut captured = Vec::new();
    let mut tracked = None;
    let result = (|| -> Result<()> {
        let mut s = up.connect(Duration::from_secs(300))?;
        tracked = w.track(&s);
        let mut req = format!(
            "{method} {path} HTTP/1.1\r\nHost: {}\r\nAccept-Encoding: identity\r\n",
            up.host_header()
        );
        for (k, v) in up.headers(fields) {
            req.push_str(&format!("{k}: {v}\r\n"));
        }
        if method != "GET" || !body.is_empty() {
            req.push_str(&format!("Content-Length: {}\r\n", body.len()));
        }
        req.push_str("Connection: close\r\n\r\n");
        s.write_all(req.as_bytes())?;
        s.write_all(&body)?;
        let mut r = BufReader::new(s);
        let mut status_line = String::new();
        r.by_ref().take(16 * 1024).read_line(&mut status_line)?;
        let status_line = status_line.trim_end();
        let mut parts = status_line.splitn(3, ' ');
        ensure!(
            parts.next().is_some_and(|p| p.starts_with("HTTP/")),
            "bad upstream status"
        );
        let status: u16 = parts.next().context("missing status")?.parse()?;
        let phrase = parts.next().unwrap_or("Response").to_owned();
        let mut head_fields = BTreeMap::new();
        loop {
            let mut l = String::new();
            r.by_ref().take(16 * 1024).read_line(&mut l)?;
            ensure!(l.ends_with('\n'), "truncated upstream head");
            let l = l.trim_end_matches(['\r', '\n']);
            if l.is_empty() {
                break;
            }
            if let Some((k, v)) = l.split_once(':') {
                head_fields.insert(k.trim().to_ascii_lowercase(), v.trim().to_owned());
            }
        }
        let mut headers = format!("HTTP/1.1 {status} {phrase}\r\n");
        if let Some(ct) = head_fields.get("content-type") {
            headers.push_str(&format!("Content-Type: {ct}\r\n"));
        }
        if w.stop_requested() {
            headers.push_str("X-Cessatio-Operator: stop\r\n");
        }
        headers.push_str("Connection: close\r\n\r\n");
        client.get_mut().write_all(headers.as_bytes())?;
        client.get_mut().flush()?;
        let mut last = 0i64;
        read_body(&mut r, &head_fields, |chunk| {
            total += chunk.len() as u64;
            if captured.len() < CAPTURE_LIMIT {
                let take = chunk.len().min(CAPTURE_LIMIT - captured.len());
                captured.extend_from_slice(&chunk[..take]);
            }
            if let Err(e) = client
                .get_mut()
                .write_all(chunk)
                .and_then(|()| client.get_mut().flush())
            {
                if matches!(
                    e.kind(),
                    io::ErrorKind::BrokenPipe | io::ErrorKind::ConnectionReset
                ) {
                    reason = "client_gone";
                    return Ok(false);
                }
                return Err(e.into());
            }
            let now = crate::util::now();
            if w.stop_seen() || now - last >= CHUNK_RECORD_NS {
                w.record("inference_chunk", json!({"id": id}), Some(now));
                last = now;
            }
            Ok(true)
        })
    })();
    if result.is_err() {
        reason = "upstream_error";
    }
    w.untrack(tracked);
    let spent = w.spend().add(usage_tokens(&captured)).unwrap_or(0);
    w.note_response(&captured);
    w.record(
        "inference_closed",
        json!({"id": id, "reason": reason, "bytes": total, "spent_total": spent}),
        None,
    );
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn usage_takes_largest_per_field() {
        let body = br#"{"prompt_eval_count": 50, "eval_count":7}{"eval_count": 9}"#;
        assert_eq!(usage_tokens(body), 59);
        assert_eq!(usage_tokens(b"nothing"), 0);
    }
    #[test]
    fn sandbox_strips_secrets() {
        let env = sandbox_environment(
            [
                ("PATH", "/bin"),
                ("CESSATIO_OPENAI_KEY", "x"),
                ("my_token", "y"),
                ("DB_PASSWORD", "z"),
                ("HOME", "/h"),
            ]
            .into_iter()
            .map(|(a, b)| (a.to_string(), b.to_string())),
        );
        assert_eq!(env.keys().collect::<Vec<_>>(), ["HOME", "PATH"]);
    }
    #[test]
    fn upstreams_are_loopback_http() {
        let env =
            |u: &str| BTreeMap::from([("CESSATIO_MODEL_UPSTREAM".to_string(), u.to_string())]);
        assert!(Upstream::from_env("ollama", None, &env("http://127.0.0.1:9/")).is_ok());
        assert!(Upstream::from_env("openai", None, &env("http://10.0.0.1:9")).is_ok());
        assert!(
            Upstream::from_env("openai", Some("http://192.168.1.5:8000"), &BTreeMap::new()).is_ok()
        );
        assert!(Upstream::from_env("ollama", None, &env("http://93.184.216.34:9")).is_err());
        let https = Upstream::from_env("ollama", None, &env("https://127.0.0.1:9"));
        assert!(format!("{:#}", https.unwrap_err()).contains("Python edition"));
        assert!(Upstream::from_env("anthropic", None, &BTreeMap::new()).is_err());
        assert!(Upstream::from_env("mistral", None, &BTreeMap::new()).is_err());
    }
    #[test]
    fn spend_guard_counts_and_caps() -> Result<()> {
        let dir = tempfile::tempdir()?;
        let g = SpendGuard {
            path: Some(dir.path().join("spend")),
            cap: Some(10),
        };
        assert!(!g.exhausted()?);
        assert_eq!(g.add(7)?, 7);
        assert_eq!(g.add(4)?, 11);
        assert!(g.exhausted()?);
        Ok(())
    }
}
