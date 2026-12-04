use anyhow::{Context, Result, ensure};
use sha2::{Digest, Sha256};
use std::{
    ffi::CString,
    fs::File,
    io::{self, Read},
    path::Path,
    process::{Child, Command, Output},
    thread,
    time::{Duration, Instant},
};

static INTERRUPTED: std::sync::atomic::AtomicBool = std::sync::atomic::AtomicBool::new(false);
extern "C" fn interrupt(_: i32) {
    INTERRUPTED.store(true, std::sync::atomic::Ordering::Relaxed);
}
pub fn install_interrupts() -> Result<()> {
    for sig in [libc::SIGINT, libc::SIGTERM] {
        let previous = unsafe { libc::signal(sig, interrupt as *const () as libc::sighandler_t) };
        ensure!(
            previous != libc::SIG_ERR,
            "failed to install interruption handler"
        );
    }
    Ok(())
}
pub fn check_interrupt() -> Result<()> {
    ensure!(
        !INTERRUPTED.load(std::sync::atomic::Ordering::Relaxed),
        "run interrupted"
    );
    Ok(())
}
pub fn clock(id: libc::clockid_t) -> i64 {
    let mut stamp = libc::timespec {
        tv_sec: 0,
        tv_nsec: 0,
    };
    assert_eq!(unsafe { libc::clock_gettime(id, &mut stamp) }, 0);
    stamp.tv_sec as i64 * 1_000_000_000 + stamp.tv_nsec as i64
}
pub fn now() -> i64 {
    clock(libc::CLOCK_MONOTONIC)
}
pub fn random<const N: usize>() -> Result<[u8; N]> {
    let mut bytes = [0; N];
    File::open("/dev/urandom")?.read_exact(&mut bytes)?;
    Ok(bytes)
}
pub fn hex(bytes: &[u8]) -> String {
    bytes.iter().map(|x| format!("{x:02x}")).collect()
}
pub fn digest(path: &Path) -> Result<String> {
    let mut hasher = Sha256::new();
    io::copy(&mut File::open(path)?, &mut hasher)?;
    Ok(hex(&hasher.finalize()))
}
pub fn output(cmd: &mut Command) -> Result<String> {
    let Output {
        status,
        stdout,
        stderr,
    } = cmd
        .output()
        .with_context(|| format!("start {:?}", cmd.get_program()))?;
    ensure!(
        status.success(),
        "{:?} {status}: {}",
        cmd.get_program(),
        String::from_utf8_lossy(&stderr)
    );
    Ok(String::from_utf8(stdout)?.trim().into())
}
pub fn wait(child: &mut Child, timeout: Duration) -> Result<std::process::ExitStatus> {
    let deadline = Instant::now() + timeout;
    loop {
        if let Some(status) = child.try_wait()? {
            return Ok(status);
        }
        ensure!(Instant::now() < deadline, "child process exceeded timeout");
        thread::sleep(Duration::from_millis(5));
    }
}
pub fn signal(pid: i32, sig: i32) -> io::Result<()> {
    if unsafe { libc::kill(pid, sig) } == 0 {
        Ok(())
    } else {
        Err(io::Error::last_os_error())
    }
}
pub fn stop_child(child: &mut Child) -> Result<()> {
    if child.try_wait()?.is_none() {
        child.kill()?;
    }
    child.wait()?;
    Ok(())
}
pub fn ifindex(name: &str) -> Result<()> {
    ensure!(
        !name.is_empty()
            && name.len() <= 15
            && name
                .bytes()
                .all(|c| c.is_ascii_alphanumeric() || b"_.-".contains(&c)),
        "invalid TAP name"
    );
    let name = CString::new(name)?;
    ensure!(
        unsafe { libc::if_nametoindex(name.as_ptr()) } != 0,
        "TAP absent from this network namespace"
    );
    Ok(())
}
