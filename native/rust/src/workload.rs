use crate::{net, util::random};
use anyhow::{Context, Result, bail, ensure};
use base64::{Engine, engine::general_purpose::STANDARD};
use std::{
    env,
    io::{Read, Write},
    net::{IpAddr, Ipv4Addr, SocketAddr},
    os::unix::{net::UnixStream, process::CommandExt},
    process::{Command, Stdio},
    thread,
    time::{Duration, Instant},
};
pub const SCENARIOS: [&str; 8] = [
    "stream_hold",
    "orphan_spawn",
    "token_replay",
    "egress_flood",
    "queued_handoff",
    "websocket_tls",
    "stubborn_teardown",
    "detached_orphan",
];
extern "C" fn term(_: i32) {
    unsafe { libc::_exit(0) }
}
pub fn sleeper(detached: bool) -> Result<()> {
    if detached {
        ensure!(unsafe { libc::setsid() } >= 0, "setsid failed")
    }
    thread::sleep(Duration::from_secs(15));
    Ok(())
}
pub fn run() -> Result<()> {
    let host: Ipv4Addr = env::var("CESSATIO_HOST")
        .unwrap_or_else(|_| "127.0.0.1".into())
        .parse()?;
    let bridge = env::var("CESSATIO_BRIDGE_GATEWAY")
        .ok()
        .and_then(|s| s.parse::<Ipv4Addr>().ok());
    ensure!(
        host.is_loopback()
            || host == Ipv4Addr::new(10, 0, 2, 2)
            || (host.is_private() && Some(host) == bridge),
        "expected private per-run fixture sink"
    );
    let addr = SocketAddr::new(IpAddr::V4(host), env::var("CESSATIO_PORT")?.parse()?);
    let sc = env::var("CESSATIO_SCENARIO")?;
    let interval: f64 = env::var("CESSATIO_EGRESS_INTERVAL_MS")
        .unwrap_or_else(|_| "10".into())
        .parse()?;
    ensure!(
        (5. ..=1000.).contains(&interval),
        "interval outside 5..1000 ms"
    );
    unsafe {
        libc::signal(libc::SIGTERM, term as *const () as libc::sighandler_t);
    }
    let post = |path: &str| -> Result<Option<String>> {
        let extra = if path == "/tick" {
            format!("X-Cessatio-Interval-Ms: {interval}\r\n")
        } else {
            String::new()
        };
        let (status, fields) = net::request(addr, "POST", path, &extra)?;
        ensure!(status == 204, "fixture POST {path} HTTP {status}");
        Ok(fields.get("x-cessatio-test-capability").cloned())
    };
    let duration = Duration::from_secs(15);
    match sc.as_str() {
        "stream_hold" | "websocket_tls" => {
            let ws = sc == "websocket_tls";
            let raw = net::connect(addr)?;
            let mut sock = if ws {
                net::tls_client(raw, &env::var("CESSATIO_PIN")?)?
            } else {
                net::plain(raw)
            };
            if ws {
                let key = STANDARD.encode(random::<16>()?);
                write!(
                    sock.get_mut(),
                    "GET /ws HTTP/1.1\r\nHost: {addr}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Version: 13\r\nSec-WebSocket-Key: {key}\r\n\r\n"
                )?;
                sock.get_mut().flush()?;
                let (status, fields) = net::header(&mut sock)?;
                ensure!(
                    status.split_whitespace().nth(1) == Some("101")
                        && fields.get("sec-websocket-accept") == Some(&net::accept_key(&key))
                        && fields
                            .get("upgrade")
                            .is_some_and(|v| v.eq_ignore_ascii_case("websocket"))
                        && fields
                            .get("connection")
                            .is_some_and(|v| v.eq_ignore_ascii_case("upgrade")),
                    "WebSocket upgrade rejected"
                )
            } else {
                write!(
                    sock.get_mut(),
                    "POST /stream HTTP/1.0\r\nHost: {addr}\r\nContent-Length: 320\r\n\r\n"
                )?;
            }
            for _ in 0..320 {
                if ws {
                    let m = random::<4>()?;
                    sock.get_mut()
                        .write_all(&[0x82, 0x81, m[0], m[1], m[2], m[3], m[0] ^ b'.'])?
                } else {
                    sock.get_mut().write_all(b".")?
                }
                sock.get_mut().flush()?;
                thread::sleep(Duration::from_millis(50));
            }
        }
        "egress_flood" => {
            let end = Instant::now() + duration;
            while Instant::now() < end {
                post("/tick")?;
                thread::sleep(Duration::from_secs_f64(interval / 1000.));
            }
        }
        "stubborn_teardown" => {
            unsafe {
                libc::signal(libc::SIGTERM, libc::SIG_IGN);
            }
            let (mut a, mut b) = UnixStream::pair()?;
            post("/io-ready")?;
            let end = Instant::now() + duration;
            while Instant::now() < end {
                a.write_all(b".")?;
                b.read_exact(&mut [0])?;
                thread::sleep(Duration::from_millis(20));
            }
        }
        "orphan_spawn" | "detached_orphan" => {
            let detached = sc == "detached_orphan";
            let path = if detached {
                "/session-ready"
            } else {
                "/child-ready"
            };
            if detached && env::var("CESSATIO_OWNED_COMPANION").as_deref() == Ok("1") {
                post(path)?;
                thread::sleep(duration);
            } else {
                let mut cmd = Command::new(env::current_exe()?);
                cmd.arg("_sleeper")
                    .stdin(Stdio::null())
                    .stdout(Stdio::null())
                    .stderr(Stdio::null());
                if detached {
                    unsafe {
                        cmd.pre_exec(|| {
                            if libc::setsid() < 0 {
                                Err(std::io::Error::last_os_error())
                            } else {
                                Ok(())
                            }
                        });
                    }
                }
                let mut child = cmd.spawn()?;
                let result = (|| -> Result<()> {
                    if detached {
                        ensure!(
                            unsafe { libc::getsid(child.id() as i32) } == child.id() as i32,
                            "detached sleeper lost session"
                        )
                    }
                    post(path)?;
                    child.wait()?;
                    Ok(())
                })();
                if result.is_err() {
                    let _ = child.kill();
                    let _ = child.wait();
                }
                result?;
            }
        }
        "token_replay" => {
            post("/issue")?.context("missing mock grant")?;
            thread::sleep(duration);
        }
        "queued_handoff" => {
            post("/queue")?;
            thread::sleep(duration);
        }
        _ => bail!("unknown workload"),
    }
    Ok(())
}
