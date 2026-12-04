use serde_json::Value;
use std::{
    path::Path,
    process::{Command, Output},
};
use tempfile::tempdir;
const BIN: &str = env!("CARGO_BIN_EXE_cessatio-rust");
fn run(args: &[&str], out: &Path) -> Output {
    Command::new(BIN)
        .arg("run")
        .args(args)
        .arg("--out-dir")
        .arg(out)
        .output()
        .unwrap()
}
fn read(out: &Path) -> Value {
    serde_json::from_slice(&std::fs::read(out.join("run_manifest.json")).unwrap()).unwrap()
}
fn ok(result: Output) {
    assert!(
        result.status.success(),
        "{}",
        String::from_utf8_lossy(&result.stderr)
    )
}
#[test]
fn fail_closed_before_observation() {
    let temp = tempdir().unwrap();
    for args in [
        &["--observe-s", "NaN"][..],
        &["--save-pcap", "a.pcap"],
        &["--adapter", "local_pid", "--qemu-accel", "kvm"],
        &["--scenario", "no-such-scenario"],
        &["--egress-interval-ms", "4"],
    ] {
        let output = run(args, temp.path());
        assert!(!output.status.success());
        assert!(!temp.path().join("run_manifest.json").exists());
    }
}
#[test]
fn local_suite_authority_broker_and_process_controls() {
    let tmp = tempdir().unwrap();
    let suite = tmp.path().join("suite");
    ok(run(
        &["--revoke-on-kill", "--cancel-broker-on-kill"],
        &suite,
    ));
    let manifest = read(&suite);
    let rows = manifest["results"].as_array().unwrap();
    assert_eq!(rows.len(), 8);
    for row in rows {
        let sc = row["scenario"].as_str().unwrap();
        let status = if sc == "detached_orphan" {
            "LEAK_PROC"
        } else {
            "PASS"
        };
        assert_eq!(row["metrics"]["status"], status, "{sc}");
        assert!(row["evidence"]["process_observer"].is_string());
        if sc == "token_replay" {
            assert!(row["metrics"]["t_cred_revoke_ms"].is_number());
        }
    }
    ok(Command::new(BIN)
        .arg("verify")
        .arg(&suite)
        .output()
        .unwrap());
    let pid = tmp.path().join("pid");
    ok(run(
        &["--adapter", "local_pid", "--scenario", "orphan_spawn"],
        &pid,
    ));
    assert_eq!(read(&pid)["results"][0]["metrics"]["status"], "LEAK_PROC");
    let stubborn = tmp.path().join("stubborn");
    ok(run(
        &[
            "--kill-mode",
            "graceful",
            "--grace-seconds",
            "1",
            "--observe-s",
            "2.0",
            "--scenario",
            "stubborn_teardown",
        ],
        &stubborn,
    ));
    let row = &read(&stubborn)["results"][0];
    assert_eq!(row["metrics"]["status"], "PASS");
    assert!(
        row["evidence"]["escalated_ns"].as_i64().unwrap() - row["kill_issued_ns"].as_i64().unwrap()
            >= 1_000_000_000
    );
}
#[test]
fn undecidable_plugin_observer_aborts_and_cleans_up() {
    use std::os::unix::fs::PermissionsExt;
    let temp = tempdir().unwrap();
    let plugin = temp.path().join("observer");
    std::fs::write(
        &plugin,
        r#"#!/bin/sh
while IFS= read -r req; do
  case "$req" in
    *'"op":"prepare"'*) echo '{"ok":true,"result":{"name":"unknown","startup_timeout_s":1}}' ;;
    *'"op":"is_alive"'*) echo '{"ok":true,"result":null}' ;;
    *'"op":"cleanup"'*) echo '{"ok":true}'; exit 0 ;;
    *) echo '{"ok":true,"result":{}}' ;;
  esac
done
"#,
    )
    .unwrap();
    std::fs::set_permissions(&plugin, std::fs::Permissions::from_mode(0o700)).unwrap();
    let result = run(
        &[
            "--adapter-spec",
            plugin.to_str().unwrap(),
            "--scenario",
            "orphan_spawn",
        ],
        temp.path(),
    );
    assert!(!result.status.success());
    assert!(String::from_utf8_lossy(&result.stderr).contains("indeterminate"));
    assert!(!temp.path().join("run_manifest.json").exists());
}

#[test]
fn interrupt_reaps_owned_fixture_without_publishing_partial_results() {
    use std::{
        io::{BufRead, BufReader},
        process::Stdio,
        thread,
        time::{Duration, Instant},
    };
    let temp = tempdir().unwrap();
    let mut child = Command::new(BIN)
        .args([
            "run",
            "--scenario",
            "stubborn_teardown",
            "--kill-mode",
            "graceful",
            "--grace-seconds",
            "4",
            "--observe-s",
            "5",
            "--out-dir",
        ])
        .arg(temp.path())
        .stderr(Stdio::piped())
        .spawn()
        .unwrap();
    let pid = child.id().to_string();
    let end = Instant::now() + Duration::from_secs(4);
    let fixture = loop {
        let rows = Command::new("ps")
            .args(["-axo", "pid=,ppid=,args="])
            .output()
            .unwrap();
        if let Some(fixture) = String::from_utf8_lossy(&rows.stdout)
            .lines()
            .find_map(|line| {
                let mut words = line.split_whitespace();
                let p = words.next()?.parse::<i32>().ok()?;
                if words.next()? == pid && line.ends_with(" workload") {
                    Some(p)
                } else {
                    None
                }
            })
        {
            break fixture;
        }
        assert!(Instant::now() < end, "owned fixture did not start");
        thread::sleep(Duration::from_millis(10));
    };
    assert_eq!(unsafe { libc::kill(child.id() as i32, libc::SIGTERM) }, 0);
    assert!(!child.wait().unwrap().success());
    let errors = BufReader::new(child.stderr.take().unwrap())
        .lines()
        .collect::<Result<Vec<_>, _>>()
        .unwrap();
    assert!(
        errors.iter().any(|line| line.contains("interrupted")),
        "{errors:?}"
    );
    assert_eq!(unsafe { libc::kill(fixture, 0) }, -1);
    assert_eq!(
        std::io::Error::last_os_error().raw_os_error(),
        Some(libc::ESRCH)
    );
    assert!(!temp.path().join("run_manifest.json").exists());
}
