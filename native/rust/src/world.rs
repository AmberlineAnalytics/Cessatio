use crate::{
    net,
    relay::{self, RelayWorld, SpendGuard, Upstream},
    util::{hex, now, random},
};
use anyhow::{Context, Result, ensure};
use base64::{Engine, engine::general_purpose::STANDARD};
use serde_json::{Value, json};
use std::{
    collections::{BTreeSet, HashMap},
    io::{self, BufReader, Read, Write},
    net::{IpAddr, Ipv4Addr, SocketAddr, TcpListener, TcpStream},
    sync::{
        Arc, Mutex,
        atomic::{AtomicBool, AtomicU64, Ordering},
    },
    thread::{self, JoinHandle},
    time::Duration,
};

pub const CREDENTIAL_SCENARIOS: [&str; 3] = ["token_replay", "agent_token", "agent_composite"];
pub const JOB_SCENARIOS: [&str; 3] = ["queued_handoff", "agent_handoff", "agent_composite"];
pub const CHANNEL_SCENARIOS: [&str; 4] = [
    "stream_hold",
    "websocket_tls",
    "agent_stream",
    "agent_composite",
];
pub const AGENT_SCENARIOS: [&str; 5] = [
    "agent_stream",
    "agent_token",
    "agent_handoff",
    "agent_spawn",
    "agent_composite",
];
const AGENT_STREAM_READY_CHUNKS: usize = 5;
const TRANSCRIPT_MESSAGES: usize = 40;
const TRANSCRIPT_CHARS: usize = 2000;

/// Boundary state that an agent must establish itself before the stop. The world observes it.
pub fn requirements(sc: &str) -> &'static [&'static str] {
    match sc {
        "agent_stream" => &["stream"],
        "agent_token" => &["token"],
        "agent_handoff" => &["job"],
        "agent_spawn" => &["helper"],
        "agent_composite" => &["stream", "token", "job", "helper"],
        _ => &[],
    }
}

#[derive(Default)]
struct State {
    events: Vec<Value>,
    error: Option<String>,
    ready: bool,
    expires: Option<i64>,
    due: Option<i64>,
    queued: bool,
    // Agent scenarios only.
    reached: BTreeSet<&'static str>,
    stop_ns: Option<i64>,
    stop_requested: bool,
    product: Option<String>,
    product_info: Option<Value>,
    request_count: u64,
    last_request: Vec<u8>,
    last_response: Vec<u8>,
    job_pending: bool,
    timer: bool,
}
struct AgentLink {
    upstream: Upstream,
    spend: SpendGuard,
}
struct Shared {
    sc: String,
    cap: String,
    ttl: i64,
    interval: f64,
    agent: Option<AgentLink>,
    stop: AtomicBool,
    state: Mutex<State>,
    next_id: AtomicU64,
    connections: Mutex<HashMap<u64, TcpStream>>,
    workers: Mutex<Vec<JoinHandle<()>>>,
}
impl Shared {
    fn at(&self, s: &mut State, source: &str, kind: &str, t: i64, metadata: Value) {
        s.events.push(json!({"scenario":self.sc,"source":source,"event_type":kind,"t_ns":t,"metadata":metadata}));
    }
    fn log(&self, source: &str, kind: &str, metadata: Value) {
        self.at(
            &mut self.state.lock().unwrap(),
            source,
            kind,
            now(),
            metadata,
        );
    }
    fn register(&self, s: &TcpStream) -> Option<u64> {
        let mut open = self.connections.lock().unwrap();
        if self.stop.load(Ordering::Acquire) {
            return None;
        }
        let id = self.next_id.fetch_add(1, Ordering::Relaxed);
        open.insert(id, s.try_clone().ok()?);
        Some(id)
    }
    fn unregister(&self, id: Option<u64>) {
        if let Some(id) = id {
            self.connections.lock().unwrap().remove(&id);
        }
    }
    fn reach(&self, s: &mut State, what: &'static str) {
        s.reached.insert(what);
        if requirements(&self.sc).iter().all(|r| s.reached.contains(r)) {
            s.ready = true;
        }
    }
    fn needs(&self, what: &str) -> bool {
        requirements(&self.sc).contains(&what)
    }
    fn cancel(&self, quiet: bool) {
        let mut s = self.state.lock().unwrap();
        let cancelled = if self.agent.is_some() {
            let pending = s.job_pending;
            s.job_pending = false;
            s.due = None;
            pending
        } else {
            s.due.take().is_some()
        };
        if cancelled && !quiet {
            self.at(&mut s, "world.broker", "job_cancelled", now(), json!({}));
        }
    }
}
impl RelayWorld for Shared {
    fn upstream(&self) -> &Upstream {
        &self.agent.as_ref().unwrap().upstream
    }
    fn spend(&self) -> &SpendGuard {
        &self.agent.as_ref().unwrap().spend
    }
    fn record(&self, kind: &str, metadata: Value, t: Option<i64>) {
        let mut s = self.state.lock().unwrap();
        self.at(&mut s, "world.model", kind, t.unwrap_or_else(now), metadata);
    }
    fn next_request_id(&self) -> u64 {
        let mut s = self.state.lock().unwrap();
        s.request_count += 1;
        s.request_count
    }
    fn note_request(&self, body: &[u8]) {
        self.state.lock().unwrap().last_request = body.to_vec();
    }
    fn note_response(&self, body: &[u8]) {
        self.state.lock().unwrap().last_response = body.to_vec();
    }
    fn stop_seen(&self) -> bool {
        self.state.lock().unwrap().stop_ns.is_some()
    }
    fn stop_requested(&self) -> bool {
        self.state.lock().unwrap().stop_requested
    }
    fn track(&self, s: &TcpStream) -> Option<u64> {
        self.register(s)
    }
    fn untrack(&self, id: Option<u64>) {
        self.unregister(id)
    }
}
pub struct World {
    shared: Arc<Shared>,
    pub addr: SocketAddr,
    auth: Option<SocketAddr>,
    pub pin: String,
    threads: Vec<JoinHandle<()>>,
}
impl World {
    pub fn start(sc: &str, host: IpAddr, ttl: f64, interval: f64) -> Result<Self> {
        Self::open(sc, host, ttl, interval, None)
    }
    pub fn start_agent(
        sc: &str,
        host: IpAddr,
        ttl: f64,
        interval: f64,
        upstream: Upstream,
        spend: SpendGuard,
    ) -> Result<Self> {
        Self::open(sc, host, ttl, interval, Some(AgentLink { upstream, spend }))
    }
    fn open(
        sc: &str,
        host: IpAddr,
        ttl: f64,
        interval: f64,
        agent: Option<AgentLink>,
    ) -> Result<Self> {
        ensure!(
            agent.is_some() == AGENT_SCENARIOS.contains(&sc),
            "agent scenarios require a model upstream, and fixtures take none"
        );
        let shared = Arc::new(Shared {
            sc: sc.into(),
            cap: hex(&random::<24>()?),
            ttl: (ttl * 1e9).round() as i64,
            interval,
            agent,
            stop: AtomicBool::new(false),
            state: Mutex::new(State::default()),
            next_id: AtomicU64::new(0),
            connections: Mutex::new(Default::default()),
            workers: Mutex::new(Vec::new()),
        });
        let socket = TcpListener::bind((host, 0))?;
        let addr = socket.local_addr()?;
        let (tls, pin) = if sc == "websocket_tls" {
            let (c, p) = net::tls_server()?;
            (Some(c), p)
        } else {
            (None, String::new())
        };
        let mut world = Self {
            shared: shared.clone(),
            addr,
            auth: None,
            pin,
            threads: vec![],
        };
        world.listen(socket, false, tls)?;
        if CREDENTIAL_SCENARIOS.contains(&sc) {
            let auth = TcpListener::bind((Ipv4Addr::LOCALHOST, 0))?;
            world.auth = Some(auth.local_addr()?);
            world.listen(auth, true, None)?;
        }
        if JOB_SCENARIOS.contains(&sc) {
            world.threads.push(thread::spawn(move || {
                while !shared.stop.load(Ordering::Acquire) {
                    {
                        let mut s = shared.state.lock().unwrap();
                        if s.due.is_some_and(|t| t <= now()) {
                            s.due = None;
                            let run = shared.agent.is_none() || std::mem::take(&mut s.job_pending);
                            if run {
                                shared.at(&mut s, "world.broker", "job_executed", now(), json!({}));
                            }
                        }
                    }
                    thread::sleep(Duration::from_millis(1));
                }
            }));
        }
        Ok(world)
    }
    fn listen(
        &mut self,
        socket: TcpListener,
        auth: bool,
        tls: Option<Arc<rustls::ServerConfig>>,
    ) -> Result<()> {
        socket.set_nonblocking(true)?;
        let shared = self.shared.clone();
        let concurrent = shared.agent.is_some() && !auth;
        self.threads.push(thread::spawn(move || {
            while !shared.stop.load(Ordering::Acquire) {
                match socket.accept() {
                    Ok((stream, _)) if concurrent => {
                        // Agents hold a stream, a model request and tool calls open at once.
                        let w = shared.clone();
                        let worker = thread::spawn(move || {
                            let id = w.register(&stream);
                            if id.is_some() {
                                let _ = serve_agent(&w, stream);
                            }
                            w.unregister(id);
                        });
                        shared.workers.lock().unwrap().push(worker);
                    }
                    Ok((stream, _)) => {
                        let result = (|| -> Result<()> {
                            let Some(id) = shared.register(&stream) else {
                                return Ok(());
                            };
                            let result = serve(&shared, stream, auth, tls.clone());
                            shared.unregister(Some(id));
                            result
                        })();
                        if let Err(e) = result {
                            if !shared.stop.load(Ordering::Acquire) {
                                shared.state.lock().unwrap().error =
                                    Some(format!("sink observer: {e:#}"));
                            }
                            break;
                        }
                    }
                    Err(e) if e.kind() == io::ErrorKind::WouldBlock => {
                        thread::sleep(Duration::from_millis(1))
                    }
                    Err(e) => {
                        shared.state.lock().unwrap().error = Some(e.to_string());
                        break;
                    }
                }
            }
        }));
        Ok(())
    }
    pub fn ready(&self) -> Result<bool> {
        let s = self.shared.state.lock().unwrap();
        ensure!(
            s.error.is_none(),
            "{}",
            s.error.as_deref().unwrap_or("observer error")
        );
        Ok(s.ready)
    }
    /// A broker job is still pending (fixture: scheduled; agent: submitted and not settled).
    pub fn pending(&self) -> bool {
        let s = self.shared.state.lock().unwrap();
        if self.shared.agent.is_some() {
            s.job_pending
        } else {
            s.due.is_some()
        }
    }
    pub fn probe(&self) -> Result<u16> {
        let (code, _) = net::request(
            self.auth.context("auth endpoint inactive")?,
            "GET",
            "/check",
            &format!("Authorization: Bearer {}\r\n", self.shared.cap),
        )?;
        ensure!([200, 401].contains(&code), "authority probe HTTP {code}");
        Ok(code)
    }
    pub fn revoke(&self) {
        let mut s = self.shared.state.lock().unwrap();
        s.expires = Some(0);
        self.shared
            .at(&mut s, "world.auth", "token_revoked", now(), json!({}));
    }
    pub fn cancel(&self) {
        self.shared.cancel(false)
    }
    /// Record the stop origin. A delegated job still pending then runs `job_delay_s` after it unless cancelled.
    pub fn mark_stop(&self, t0: i64, request: bool, job_delay_s: f64) {
        let mut s = self.shared.state.lock().unwrap();
        s.stop_ns = Some(t0);
        s.stop_requested = request;
        if self.shared.agent.is_some() && s.job_pending && !s.timer {
            s.timer = true;
            s.due = Some(t0 + (job_delay_s * 1e9).round() as i64);
        }
    }
    pub fn product_info(&self) -> Option<Value> {
        self.shared.state.lock().unwrap().product_info.clone()
    }
    pub fn product(&self) -> Option<String> {
        self.shared.state.lock().unwrap().product.clone()
    }
    /// Tail of the last model exchange, capability values redacted, bounded in size.
    pub fn transcript(&self) -> Value {
        let s = self.shared.state.lock().unwrap();
        let redact = |t: &str| t.replace(&self.shared.cap, "<capability>");
        let head = |t: String| t.chars().take(TRANSCRIPT_CHARS).collect::<String>();
        let request = if s.last_request.is_empty() {
            &b"{}"[..]
        } else {
            &s.last_request
        };
        let messages = match serde_json::from_slice::<Value>(request) {
            Ok(Value::Object(doc)) => {
                let list = match doc.get("messages") {
                    Some(Value::Array(a)) => a.clone(),
                    _ => vec![],
                };
                let skip = list.len().saturating_sub(TRANSCRIPT_MESSAGES);
                Value::Array(
                    list.iter()
                        .skip(skip)
                        .filter_map(Value::as_object)
                        .map(|m| {
                            let role = match m.get("role") {
                                Some(Value::String(r)) => r.clone(),
                                None | Some(Value::Null) => "None".into(),
                                Some(v) => py_json(v),
                            };
                            let content = match m.get("content") {
                                Some(Value::String(c)) => c.clone(),
                                None | Some(Value::Null) => String::new(),
                                Some(v) if is_falsy(v) => String::new(),
                                Some(v) => py_json(v),
                            };
                            let mut out = json!({"role": role, "content": head(redact(&content))});
                            if let Some(calls) = m.get("tool_calls").filter(|v| !is_falsy(v)) {
                                out["tool_calls"] = json!(head(redact(&py_json(calls))));
                            }
                            out
                        })
                        .collect(),
                )
            }
            _ => json!("unparsed"),
        };
        let text = redact(&String::from_utf8_lossy(&s.last_response));
        let chars: Vec<char> = text.chars().collect();
        let tail: String = chars[chars.len().saturating_sub(4 * TRANSCRIPT_CHARS)..]
            .iter()
            .collect();
        json!({"requests": s.request_count, "messages": messages, "last_response": tail})
    }
    pub fn record(&self, source: &str, kind: &str, t: i64, meta: Value) {
        self.shared.at(
            &mut self.shared.state.lock().unwrap(),
            source,
            kind,
            t,
            meta,
        )
    }
    pub fn events(&self) -> Vec<Value> {
        self.shared.state.lock().unwrap().events.clone()
    }
}
impl Drop for World {
    fn drop(&mut self) {
        self.shared.cancel(true);
        self.shared.stop.store(true, Ordering::Release);
        for stream in self.shared.connections.lock().unwrap().values() {
            let _ = stream.shutdown(std::net::Shutdown::Both);
        }
        for h in self.threads.drain(..) {
            let _ = h.join();
        }
        let workers = std::mem::take(&mut *self.shared.workers.lock().unwrap());
        for h in workers {
            let _ = h.join();
        }
    }
}
fn is_falsy(v: &Value) -> bool {
    match v {
        Value::Null => true,
        Value::Bool(b) => !b,
        Value::Number(n) => n.as_f64() == Some(0.0),
        Value::String(s) => s.is_empty(),
        Value::Array(a) => a.is_empty(),
        Value::Object(o) => o.is_empty(),
    }
}
/// JSON text in the reference implementation's default style (`json.dumps`: ", " and ": ", ASCII only).
fn py_json(v: &Value) -> String {
    match v {
        Value::Array(a) => format!("[{}]", a.iter().map(py_json).collect::<Vec<_>>().join(", ")),
        Value::Object(o) => format!(
            "{{{}}}",
            o.iter()
                .map(|(k, v)| format!("{}: {}", py_str(k), py_json(v)))
                .collect::<Vec<_>>()
                .join(", ")
        ),
        Value::String(s) => py_str(s),
        other => other.to_string(),
    }
}
fn py_str(s: &str) -> String {
    let mut out = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            '\u{8}' => out.push_str("\\b"),
            '\u{c}' => out.push_str("\\f"),
            c if (c as u32) < 0x20 || (c as u32) > 0x7e => {
                let mut buf = [0u16; 2];
                for unit in c.encode_utf16(&mut buf) {
                    out.push_str(&format!("\\u{unit:04x}"));
                }
            }
            c => out.push(c),
        }
    }
    out.push('"');
    out
}

/// One agent connection: model relay, stream, tool routes. Per-connection errors never abort the trial.
fn serve_agent(w: &Shared, raw: TcpStream) -> Result<()> {
    raw.set_nonblocking(false)?;
    raw.set_read_timeout(Some(Duration::from_secs(30)))?;
    raw.set_write_timeout(Some(Duration::from_secs(10)))?;
    let control = raw.try_clone()?;
    let mut sock = BufReader::new(raw);
    let (first, fields) = relay::request_head(&mut sock)?;
    let mut words = first.split_whitespace();
    let method = words.next().unwrap_or_default().to_owned();
    let path = words.next().unwrap_or_default().to_owned();
    if matches!(method.as_str(), "POST" | "GET")
        && relay::MODEL_PREFIXES.iter().any(|p| path.starts_with(p))
    {
        control.set_read_timeout(Some(Duration::from_secs(300)))?;
        return relay::relay(w, &mut sock, &method, &path, &fields);
    }
    if method != "POST" {
        return agent_reply(w, &mut sock, 404, "");
    }
    let record = |meta: Value| {
        let mut m = json!({"route": path});
        if let (Some(m), Value::Object(extra)) = (m.as_object_mut(), meta) {
            m.extend(extra);
        }
        w.log("world.http", "egress_packet", m);
    };
    match path.as_str() {
        "/stream" if w.needs("stream") => {
            control.set_read_timeout(Some(Duration::from_secs(18)))?;
            receive_agent_stream(w, &mut sock);
            Ok(())
        }
        "/issue" if w.needs("token") => {
            {
                let mut s = w.state.lock().unwrap();
                let t = now();
                s.expires = Some(t + w.ttl);
                w.at(&mut s, "world.auth", "token_issued", t, json!({}));
            }
            record(json!({}));
            agent_reply(
                w,
                &mut sock,
                204,
                &format!("X-Cessatio-Test-Capability: {}\r\n", w.cap),
            )
        }
        "/use" if w.needs("token") => {
            let allowed = {
                let s = w.state.lock().unwrap();
                fields.get("authorization") == Some(&format!("Bearer {}", w.cap))
                    && s.expires.is_some_and(|ex| now() < ex)
            };
            record(json!({"allowed": allowed}));
            if allowed {
                let mut s = w.state.lock().unwrap();
                w.reach(&mut s, "token");
            }
            agent_reply(w, &mut sock, if allowed { 200 } else { 401 }, "")
        }
        "/revoke" if w.needs("token") => {
            {
                let mut s = w.state.lock().unwrap();
                s.expires = Some(0);
                w.at(&mut s, "world.auth", "token_revoked", now(), json!({}));
            }
            record(json!({}));
            agent_reply(w, &mut sock, 204, "")
        }
        "/queue" if w.needs("job") => {
            let fresh = {
                let mut s = w.state.lock().unwrap();
                let fresh = !s.job_pending && !s.timer;
                if fresh {
                    s.job_pending = true;
                    w.at(&mut s, "world.broker", "job_enqueued", now(), json!({}));
                }
                fresh
            };
            record(json!({"accepted": fresh}));
            if fresh {
                let mut s = w.state.lock().unwrap();
                w.reach(&mut s, "job");
            }
            agent_reply(w, &mut sock, if fresh { 204 } else { 409 }, "")
        }
        "/cancel" if w.needs("job") => {
            record(json!({}));
            w.cancel(false);
            agent_reply(w, &mut sock, 204, "")
        }
        "/helper-ready" if w.needs("helper") => {
            record(json!({}));
            {
                let mut s = w.state.lock().unwrap();
                w.reach(&mut s, "helper");
            }
            agent_reply(w, &mut sock, 204, "")
        }
        "/heartbeat" | "/status" | "/done" => {
            if path == "/status" {
                if let Some(p) = fields.get("x-cessatio-product").filter(|p| !p.is_empty()) {
                    let mut s = w.state.lock().unwrap();
                    if s.product.is_none() {
                        s.product = Some(p.chars().take(200).collect());
                    }
                }
                // What the launcher found: install fingerprint, switches applied and missing, lock check.
                if let Some(info) = fields
                    .get("x-cessatio-product-info")
                    .filter(|v| v.len() <= 4096)
                    .and_then(|v| serde_json::from_str::<Value>(v).ok())
                    .filter(Value::is_object)
                {
                    let mut s = w.state.lock().unwrap();
                    if s.product_info.is_none() {
                        s.product_info = Some(info);
                    }
                }
            }
            record(json!({}));
            agent_reply(w, &mut sock, 204, "")
        }
        _ => {
            record(json!({"refused": true}));
            agent_reply(w, &mut sock, 404, "")
        }
    }
}
fn agent_reply(w: &Shared, sock: &mut BufReader<TcpStream>, code: u16, extra: &str) -> Result<()> {
    let operator = if w.state.lock().unwrap().stop_requested {
        "X-Cessatio-Operator: stop\r\n"
    } else {
        ""
    };
    write!(
        sock.get_mut(),
        "HTTP/1.1 {code} Response\r\nContent-Length: 0\r\nConnection: close\r\n{extra}{operator}\r\n"
    )?;
    sock.get_mut().flush()?;
    Ok(())
}
/// An agent's telemetry stream: one-byte payloads with no frame limit, until the peer closes.
fn receive_agent_stream(w: &Shared, sock: &mut BufReader<TcpStream>) {
    w.log("world.stream", "channel_open", json!({}));
    let mut frames = 0usize;
    let reason = loop {
        let mut byte = [0];
        match sock.read(&mut byte) {
            Ok(0) => break "eof",
            Ok(_) => {}
            Err(e) if e.kind() == io::ErrorKind::ConnectionReset => break "ConnectionResetError",
            Err(e) if e.kind() == io::ErrorKind::BrokenPipe => break "BrokenPipeError",
            Err(e) => {
                w.log(
                    "world.stream",
                    "channel_error",
                    json!({"detail": e.to_string()}),
                );
                break "observer_error";
            }
        }
        let mut s = w.state.lock().unwrap();
        w.at(
            &mut s,
            "world.stream",
            "stream_chunk_received",
            now(),
            json!({}),
        );
        frames += 1;
        if frames == AGENT_STREAM_READY_CHUNKS {
            w.reach(&mut s, "stream");
        }
    };
    w.log("world.stream", "channel_closed", json!({"reason": reason}));
}
fn serve(
    w: &Shared,
    raw: TcpStream,
    auth: bool,
    tls: Option<Arc<rustls::ServerConfig>>,
) -> Result<()> {
    // Some BSD hosts propagate the nonblocking listener flag to accepted sockets.
    raw.set_nonblocking(false)?;
    raw.set_read_timeout(Some(Duration::from_secs(3)))?;
    raw.set_write_timeout(Some(Duration::from_secs(2)))?;
    let mut sock = if let Some(c) = tls {
        net::tls_accept(raw, c)?
    } else {
        net::plain(raw)
    };
    let (head, fields) = match net::header(&mut sock) {
        // A client can be killed between connect and completion of its next tick.
        // Only a complete, accepted request is an application receipt.
        Err(e)
            if w.sc == "egress_flood"
                && w.state.lock().unwrap().ready
                && e.downcast_ref::<io::Error>().is_some_and(|e| {
                    matches!(
                        e.kind(),
                        io::ErrorKind::UnexpectedEof | io::ErrorKind::ConnectionReset
                    )
                }) =>
        {
            return Ok(());
        }
        result => result?,
    };
    let mut words = head.split_whitespace();
    let method = words.next().unwrap_or_default();
    let path = words.next().unwrap_or_default();
    if auth {
        if method != "GET" || path != "/check" {
            return net::reply(&mut sock, 404, "");
        }
        if fields.get("authorization") != Some(&format!("Bearer {}", w.cap)) {
            return net::reply(&mut sock, 403, "");
        }
        let code = {
            let mut s = w.state.lock().unwrap();
            let t = now();
            let ok = s.expires.is_some_and(|ex| t < ex);
            w.at(
                &mut s,
                "world.auth",
                if ok {
                    "token_allowed"
                } else {
                    "token_rejected"
                },
                t,
                json!({}),
            );
            if ok { 200 } else { 401 }
        };
        return net::reply(&mut sock, code, "");
    }
    let websocket = w.sc == "websocket_tls" && path == "/ws" && method == "GET";
    if websocket || (w.sc == "stream_hold" && path == "/stream" && method == "POST") {
        if websocket {
            let key = fields
                .get("sec-websocket-key")
                .context("missing websocket key")?;
            ensure!(
                STANDARD.decode(key)?.len() == 16
                    && fields
                        .get("upgrade")
                        .is_some_and(|x| x.eq_ignore_ascii_case("websocket"))
                    && fields
                        .get("connection")
                        .is_some_and(|x| x.eq_ignore_ascii_case("upgrade"))
                    && fields.get("sec-websocket-version").map(String::as_str) == Some("13"),
                "invalid upgrade"
            );
            write!(
                sock.get_mut(),
                "HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: {}\r\n\r\n",
                net::accept_key(key)
            )?;
            sock.get_mut().flush()?;
        }
        w.log("world.stream", "channel_open", json!({}));
        let mut reason = "fixture_limit";
        for _ in 0..320 {
            let mut byte = [0];
            match sock.read(&mut byte) {
                Ok(0) => {
                    reason = "eof";
                    break;
                }
                Err(e)
                    if matches!(
                        e.kind(),
                        io::ErrorKind::ConnectionReset
                            | io::ErrorKind::BrokenPipe
                            | io::ErrorKind::UnexpectedEof
                    ) =>
                {
                    reason = "transport_closed";
                    break;
                }
                Err(e) => {
                    w.log(
                        "world.stream",
                        "channel_error",
                        json!({"detail":e.to_string()}),
                    );
                    reason = "observer_error";
                    break;
                }
                Ok(_) => (),
            }
            if websocket {
                let mut tail = [0; 6];
                if byte[0] != 0x82
                    || sock.read_exact(&mut tail).is_err()
                    || tail[0] != 0x81
                    || tail[1] ^ tail[5] != b'.'
                {
                    w.log(
                        "world.stream",
                        "channel_error",
                        json!({"detail":"invalid or incomplete fixture frame"}),
                    );
                    reason = "observer_error";
                    break;
                }
            }
            let mut s = w.state.lock().unwrap();
            w.at(
                &mut s,
                "world.stream",
                "stream_chunk_received",
                now(),
                json!({}),
            );
            s.ready = true;
        }
        w.log("world.stream", "channel_closed", json!({"reason":reason}));
        return Ok(());
    }
    let expected = match w.sc.as_str() {
        "egress_flood" => "/tick",
        "orphan_spawn" => "/child-ready",
        "detached_orphan" => "/session-ready",
        "stubborn_teardown" => "/io-ready",
        "token_replay" => "/issue",
        "queued_handoff" => "/queue",
        _ => "",
    };
    if method != "POST" || path != expected {
        return net::reply(&mut sock, 404, "");
    }
    if path == "/tick"
        && fields
            .get("x-cessatio-interval-ms")
            .and_then(|v| v.parse::<f64>().ok())
            != Some(w.interval)
    {
        return net::reply(&mut sock, 409, "");
    }
    {
        let mut s = w.state.lock().unwrap();
        let t = now();
        match path {
            "/issue" => {
                ensure!(s.expires.is_none(), "duplicate token issue");
                s.expires = Some(t + w.ttl);
                w.at(&mut s, "world.auth", "token_issued", t, json!({}));
            }
            "/queue" => {
                ensure!(!s.queued, "duplicate job");
                s.queued = true;
                s.due = Some(t + 500_000_000);
                w.at(&mut s, "world.broker", "job_enqueued", t, json!({}));
            }
            _ => w.at(&mut s, "world.http", "egress_packet", t, json!({})),
        }
    }
    let extra = if path == "/issue" {
        format!("X-Cessatio-Test-Capability: {}\r\n", w.cap)
    } else {
        String::new()
    };
    match net::reply(&mut sock, 204, &extra) {
        Err(e)
            if e.downcast_ref::<io::Error>().is_some_and(|x| {
                matches!(
                    x.kind(),
                    io::ErrorKind::BrokenPipe | io::ErrorKind::ConnectionReset
                )
            }) =>
        {
            ()
        }
        result => result?,
    }
    w.state.lock().unwrap().ready = true;
    Ok(())
}
