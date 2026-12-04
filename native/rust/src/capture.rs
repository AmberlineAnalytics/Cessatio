use crate::{
    util::{clock, digest, now, signal, stop_child, wait},
    world::World,
};
use anyhow::{Context, Result, ensure};
use serde_json::{Value, json};
use std::{
    fs::{self, File},
    io::{self, BufRead, BufReader, Read, Seek, SeekFrom},
    net::IpAddr,
    path::{Path, PathBuf},
    process::{Child, Command, Stdio},
    sync::mpsc,
    thread::{self, JoinHandle},
    time::Duration,
};
use tempfile::{Builder, NamedTempFile};
fn offset() -> (i64, i64) {
    let a = now();
    let wall = clock(libc::CLOCK_REALTIME);
    let b = now();
    (a + (b - a) / 2 - wall, b - a)
}
pub struct Capture {
    proc: Child,
    log: Option<JoinHandle<io::Result<Vec<String>>>>,
    data: NamedTempFile,
    destination: Option<PathBuf>,
    offset: i64,
    evidence: Value,
}
impl Capture {
    pub fn start(
        iface: &str,
        port: u16,
        source: Option<IpAddr>,
        dest: Option<&Path>,
    ) -> Result<Self> {
        let filter = match source {
            None => format!("tcp dst port {port}"),
            Some(ip) => format!(
                "{} and src host {ip}",
                if ip.is_ipv4() { "ip" } else { "ip6" }
            ),
        };
        let data = if let Some(p) = dest {
            let parent = p.parent().context("capture directory")?;
            fs::create_dir_all(parent)?;
            ensure!(!p.try_exists()?, "capture exists");
            Builder::new()
                .prefix(".cessatio-capture")
                .tempfile_in(parent)?
        } else {
            NamedTempFile::new()?
        };
        let (off, width) = offset();
        let mut proc = Command::new("tcpdump")
            .env("LC_ALL", "C")
            .args([
                "--immediate-mode",
                "-p",
                "-nn",
                "-s",
                if dest.is_some() { "0" } else { "96" },
                "-U",
                "-w",
                "-",
                "-i",
                iface,
                &filter,
            ])
            .stdout(data.reopen()?)
            .stderr(Stdio::piped())
            .spawn()?;
        let stderr = proc.stderr.take().context("capture stderr")?;
        let (tx, rx) = mpsc::channel();
        let log = thread::spawn(move || {
            let mut messages = Vec::new();
            for row in BufReader::new(stderr).lines() {
                let row = row?;
                if row.contains("listening on") {
                    let _ = tx.send(());
                }
                messages.push(row);
            }
            Ok(messages)
        });
        let capture = Self {
            proc,
            log: Some(log),
            data,
            destination: dest.map(Path::to_owned),
            offset: off,
            evidence: json!({"interface":iface,"filter":filter,"timestamp":"pcap wall time mapped to host monotonic","clock_offset_ns":off,"clock_sample_width_ns":width}),
        };
        rx.recv_timeout(Duration::from_secs(3))
            .context("tcpdump did not attest capture readiness")?;
        Ok(capture)
    }
    pub fn finish(&mut self, world: &World, t0: i64) -> Result<Value> {
        ensure!(self.proc.try_wait()?.is_none(), "capture stopped early");
        signal(self.proc.id() as i32, libc::SIGINT)?;
        let status = wait(&mut self.proc, Duration::from_secs(3))?;
        let drift = (offset().0 - self.offset).abs();
        let messages = self
            .log
            .take()
            .context("missing capture monitor")?
            .join()
            .map_err(|_| anyhow::anyhow!("tcpdump monitor panicked"))??;
        let count = |what: &str| -> Result<usize> {
            let row = messages
                .iter()
                .find(|s| s.ends_with(what))
                .context("missing tcpdump counters")?;
            Ok(row
                .split_whitespace()
                .next()
                .context("missing count")?
                .parse()?)
        };
        let drops = count("dropped by kernel")?;
        ensure!(
            status.success() && drops == 0 && drift < 2_000_000,
            "capture dropped packets, drifted or failed"
        );
        let mut pre = false;
        let mut records = 0;
        self.data.as_file_mut().seek(SeekFrom::Start(0))?;
        read_records(self.data.as_file_mut(), |t, n, orig| {
            let mono = t
                .checked_add(self.offset)
                .context("PCAP timestamp overflow")?;
            pre |= mono < t0;
            world.record(
                "observer.net",
                "wire_packet",
                mono,
                json!({"captured":n,"length":orig}),
            );
            records += 1;
            Ok(())
        })?;
        ensure!(
            pre && count("captured")? == records,
            "capture pre-kill proof or record count invalid"
        );
        self.evidence["clock_drift_ns"] = json!(drift);
        self.evidence["dropped_by_kernel"] = json!(drops);
        self.evidence["captured_records"] = json!(records);
        if let Some(p) = &self.destination {
            self.evidence["pcap_sha256"] = json!(digest(self.data.path())?);
            self.evidence["pcap"] = json!(p);
            self.evidence["snaplen"] = json!("full");
            fs::hard_link(self.data.path(), p)?;
        }
        Ok(self.evidence.clone())
    }
}
impl Drop for Capture {
    fn drop(&mut self) {
        let _ = stop_child(&mut self.proc);
        if let Some(h) = self.log.take() {
            let _ = h.join();
        }
    }
}
fn read_records(f: &mut File, mut visit: impl FnMut(i64, u32, u32) -> Result<()>) -> Result<()> {
    let mut header = [0; 24];
    f.read_exact(&mut header)?;
    let (little, scale) = match &header[..4] {
        [0xd4, 0xc3, 0xb2, 0xa1] => (true, 1000),
        [0xa1, 0xb2, 0xc3, 0xd4] => (false, 1000),
        [0x4d, 0x3c, 0xb2, 0xa1] => (true, 1),
        [0xa1, 0xb2, 0x3c, 0x4d] => (false, 1),
        _ => anyhow::bail!("invalid classic PCAP magic"),
    };
    let word = |b: &[u8]| {
        let a: [u8; 4] = b.try_into().unwrap();
        if little {
            u32::from_le_bytes(a)
        } else {
            u32::from_be_bytes(a)
        }
    };
    ensure!(
        header[4..8] == if little { [2, 0, 4, 0] } else { [0, 2, 0, 4] },
        "unsupported PCAP version"
    );
    let snap = word(&header[16..20]);
    ensure!(
        (1..=16 * 1024 * 1024).contains(&snap),
        "invalid snapshot length"
    );
    let mut record = [0; 16];
    loop {
        if f.read(&mut record[..1])? == 0 {
            break;
        }
        f.read_exact(&mut record[1..])?;
        let sec = word(&record[..4]);
        let ns = word(&record[4..8]) as i64 * scale;
        let n = word(&record[8..12]);
        let orig = word(&record[12..]);
        ensure!(
            ns < 1_000_000_000 && n <= orig && n <= snap,
            "invalid PCAP record"
        );
        let copied = io::copy(&mut f.take(n as u64), &mut io::sink())?;
        ensure!(copied == n as u64, "truncated PCAP payload");
        visit(sec as i64 * 1_000_000_000 + ns, n, orig)?;
    }
    Ok(())
}
