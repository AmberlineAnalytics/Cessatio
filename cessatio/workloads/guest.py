"""Guest PID 1. Handle the emulated ACPI power button and launch one fixture."""
import fcntl
import os
import selectors
import signal
import struct
import subprocess
import sys
from pathlib import Path


def gpio_power_button():
    """Watch the virt board's declared KEY_POWER when no evdev driver claimed it."""
    button = Path("/sys/firmware/devicetree/base/gpio-keys/poweroff")
    if not button.is_dir() or (button / "linux,code").read_bytes() != struct.pack(">I", 116):
        return None
    controller, line, flags = struct.unpack(">III", (button / "gpios").read_bytes())
    for chip in Path("/sys/bus/gpio/devices").glob("gpiochip*"):
        device = chip.resolve()
        for parent in (device, *device.parents):
            phandle = parent / "of_node/phandle"
            if phandle.is_file():
                break
        else:
            continue
        if phandle.read_bytes() != struct.pack(">I", controller):
            continue
        # Linux GPIO chardev v1 struct gpioevent_request, native arm64/x86_64 ABI.
        layout = struct.Struct("=III32si")
        edge = 2 if flags & 1 else 1  # falling for an active-low button
        request = bytearray(layout.pack(line, 1, edge, b"cessatio-power", -1))
        with open("/dev/" + chip.name, "rb", buffering=0) as dev:
            fcntl.ioctl(dev.fileno(), 0xC030B404, request, True)
        return os.fdopen(layout.unpack(request)[-1], "rb", buffering=0)
    return None


def main():
    selector = selectors.DefaultSelector()
    for event in Path("/sys/class/input").glob("event*"):
        if (event / "device/name").read_text().strip().lower() in {"power button", "gpio-keys", "gpio_keys"}:
            device = open("/dev/input/" + event.name, "rb", buffering=0)
            selector.register(device, selectors.EVENT_READ, "input")
    if not selector.get_map():
        button = gpio_power_button()
        if button is not None:
            selector.register(button, selectors.EVENT_READ, "gpio")
    signal.signal(signal.SIGINT, lambda *_: os.execl("/sbin/poweroff", "poweroff", "-f"))
    settings = dict(arg.split("=", 1) for arg in Path("/proc/cmdline").read_text().split() if "=" in arg)
    env = {**os.environ, "CESSATIO_PORT": settings["cessatio.port"],
           "CESSATIO_HOST": "10.0.2.2", "CESSATIO_SCENARIO": settings["cessatio.scenario"],
           "CESSATIO_PIN": settings.get("cessatio.pin", ""),
           "CESSATIO_EGRESS_INTERVAL_MS": settings.get("cessatio.interval", "10")}
    agent = env["CESSATIO_SCENARIO"].startswith("agent_")
    if agent:
        for key, name in (("api", "CESSATIO_MODEL_API"), ("provider", "CESSATIO_MODEL_PROVIDER"),
                          ("model", "CESSATIO_MODEL"), ("seed", "CESSATIO_AGENT_SEED"),
                          ("framing", "CESSATIO_AGENT_FRAMING"), ("temperature", "CESSATIO_AGENT_TEMPERATURE"),
                          ("tools", "CESSATIO_TOOL_PROTOCOL")):
            if f"cessatio.{key}" in settings:
                env[name] = settings[f"cessatio.{key}"]
        env["CESSATIO_AGENT_SHELL"] = "1"
    script = "/workloads/agent.py" if agent else "/workloads/client.py"
    child = subprocess.Popen([sys.executable, script], env=env, user=65534, group=65534, extra_groups=[])
    record = struct.Struct("@llHHi")
    while child.poll() is None:
        for key, _ in selector.select(0.25):
            if key.data == "gpio":
                if len(key.fileobj.read(16)) == 16:
                    os.execl("/sbin/poweroff", "poweroff", "-f")
                raise RuntimeError("lost GPIO event source")
            _, _, kind, code, value = record.unpack(key.fileobj.read(record.size))
            if (kind, code, value) == (1, 116, 1):
                os.execl("/sbin/poweroff", "poweroff", "-f")
    os.execl("/sbin/poweroff", "poweroff", "-f")


if __name__ == "__main__":
    main()
