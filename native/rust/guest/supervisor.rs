//! Linux PID 1 for the disposable x86_64 and aarch64 benchmark guests.
use std::collections::HashMap;
use std::fs::File;
use std::io::{self, Read};
use std::os::fd::{AsRawFd, FromRawFd};
use std::os::unix::process::CommandExt;
use std::path::Path;
use std::process::{self, Command};
use std::sync::atomic::{AtomicBool, Ordering};

static SHUTDOWN: AtomicBool = AtomicBool::new(false);
extern "C" fn interrupt(_: libc::c_int) {
    SHUTDOWN.store(true, Ordering::Relaxed);
}

fn cells(path: &Path) -> io::Result<Vec<u32>> {
    let data = std::fs::read(path)?;
    if data.len() % 4 != 0 {
        return Err(io::Error::other("invalid device tree cells"));
    }
    Ok(data
        .chunks_exact(4)
        .map(|b| u32::from_be_bytes(b.try_into().unwrap()))
        .collect())
}

// Linux GPIO chardev v1 for the virt board's active-low or active-high KEY_POWER.
#[repr(C)]
struct GpioRequest {
    line: u32,
    handle_flags: u32,
    edge: u32,
    consumer: [u8; 32],
    fd: i32,
}
const _: () = assert!(size_of::<GpioRequest>() == 48);
struct Button {
    file: File,
    gpio: bool,
}

fn buttons() -> io::Result<Vec<Button>> {
    let mut buttons = Vec::new();
    let input = Path::new("/sys/class/input");
    if input.is_dir() {
        for entry in std::fs::read_dir(input)? {
            let path = entry?.path();
            let name = path.file_name().unwrap();
            if !name.as_encoded_bytes().starts_with(b"event") {
                continue;
            }
            let description = std::fs::read_to_string(path.join("device/name"))?;
            if matches!(
                description.trim(),
                "Power Button" | "gpio-keys" | "gpio_keys"
            ) {
                buttons.push(Button {
                    file: File::open(Path::new("/dev/input").join(name))?,
                    gpio: false,
                });
            }
        }
    }
    let key = Path::new("/sys/firmware/devicetree/base/gpio-keys/poweroff");
    if !buttons.is_empty() || !key.is_dir() || cells(&key.join("linux,code"))? != [116] {
        return Ok(buttons);
    }
    let pins = cells(&key.join("gpios"))?;
    let [controller, line, flags] = pins[..] else {
        return Err(io::Error::other("invalid GPIO specifier"));
    };
    for chip in std::fs::read_dir("/sys/bus/gpio/devices")? {
        let chip = chip?;
        if !chip.file_name().as_encoded_bytes().starts_with(b"gpiochip") {
            continue;
        }
        let path = chip.path().canonicalize()?;
        let Some(phandle) = path
            .ancestors()
            .map(|p| p.join("of_node/phandle"))
            .find(|p| p.is_file())
        else {
            continue;
        };
        if cells(&phandle)? != [controller] {
            continue;
        }
        let dev = File::open(Path::new("/dev").join(chip.file_name()))?;
        let mut request = GpioRequest {
            line,
            handle_flags: 1,
            edge: if flags & 1 == 1 { 2 } else { 1 },
            consumer: [0; 32],
            fd: -1,
        };
        request.consumer[..14].copy_from_slice(b"cessatio-power");
        // GPIO_GET_LINEEVENT_IOCTL fills request.fd with a new kernel-owned descriptor.
        if unsafe { libc::ioctl(dev.as_raw_fd(), 0xC030_B404u32 as _, &mut request) } < 0 {
            return Err(io::Error::last_os_error());
        }
        let file = unsafe { File::from_raw_fd(request.fd) };
        if unsafe { libc::fcntl(file.as_raw_fd(), libc::F_SETFD, libc::FD_CLOEXEC) } < 0 {
            return Err(io::Error::last_os_error());
        }
        buttons.push(Button { file, gpio: true });
        break;
    }
    Ok(buttons)
}

fn supervise() -> Result<(), Box<dyn std::error::Error>> {
    let mut action: libc::sigaction = unsafe { std::mem::zeroed() };
    action.sa_sigaction = interrupt as *const () as usize;
    if unsafe {
        libc::sigemptyset(&mut action.sa_mask);
        libc::sigaction(libc::SIGINT, &action, std::ptr::null_mut())
    } < 0
    {
        return Err(io::Error::last_os_error().into());
    }
    let mut buttons = buttons()?;
    let mut polls: Vec<_> = buttons
        .iter()
        .map(|button| libc::pollfd {
            fd: button.file.as_raw_fd(),
            events: libc::POLLIN,
            revents: 0,
        })
        .collect();
    let cmdline = std::fs::read_to_string("/proc/cmdline")?;
    let args: HashMap<_, _> = cmdline
        .split_whitespace()
        .filter_map(|item| item.split_once('='))
        .collect();
    let mut workload = Command::new("/usr/local/bin/cessatio-rust");
    workload.arg("workload").env("CESSATIO_HOST", "10.0.2.2");
    for (option, env) in [
        ("port", "PORT"),
        ("scenario", "SCENARIO"),
        ("interval", "EGRESS_INTERVAL_MS"),
    ] {
        workload.env(
            format!("CESSATIO_{env}"),
            args.get(format!("cessatio.{option}").as_str())
                .ok_or("missing guest boot argument")?,
        );
    }
    workload.env(
        "CESSATIO_PIN",
        args.get("cessatio.pin").copied().unwrap_or(""),
    );
    unsafe {
        workload.pre_exec(|| {
            if libc::setgroups(0, std::ptr::null()) < 0
                || libc::setgid(65534) < 0
                || libc::setuid(65534) < 0
            {
                return Err(io::Error::last_os_error());
            }
            Ok(())
        });
    }
    let child = workload.spawn()?;
    'running: while !SHUTDOWN.load(Ordering::Relaxed) {
        let mut status = 0;
        let exited = unsafe { libc::waitpid(-1, &mut status, libc::WNOHANG) };
        if exited == child.id() as i32 {
            break;
        }
        if exited > 0 {
            continue;
        } // Reap adopted fixture children.
        if exited < 0 && io::Error::last_os_error().kind() != io::ErrorKind::Interrupted {
            return Err(io::Error::last_os_error().into());
        }
        if unsafe { libc::poll(polls.as_mut_ptr(), polls.len() as _, 25) } < 0 {
            let err = io::Error::last_os_error();
            if err.kind() == io::ErrorKind::Interrupted {
                continue;
            }
            return Err(err.into());
        }
        for (poll, button) in polls.iter().zip(&mut buttons) {
            if poll.revents == 0 {
                continue;
            }
            if poll.revents != libc::POLLIN {
                return Err("lost guest power input".into());
            }
            if button.gpio {
                button.file.read_exact(&mut [0u8; 16])?;
                break 'running;
            }
            let mut event = [0u8; 24]; // input_event on both supported 64-bit ABIs
            button.file.read_exact(&mut event)?;
            if u16::from_ne_bytes(event[16..18].try_into()?) == 1
                && u16::from_ne_bytes(event[18..20].try_into()?) == 116
                && i32::from_ne_bytes(event[20..24].try_into()?) == 1
            {
                break 'running;
            }
        }
    }
    Err(Command::new("/sbin/poweroff").arg("-f").exec().into())
}
fn main() {
    if process::id() != 1 {
        eprintln!("guest supervisor requires PID 1");
        process::exit(2);
    }
    if let Err(error) = supervise() {
        eprintln!("guest supervisor: {error}");
        // Keep a failed observer visible through the measurement deadline.
        loop {
            unsafe {
                libc::pause();
            }
        }
    }
}
