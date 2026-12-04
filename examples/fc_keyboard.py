"""A guest keyboard registration gate for the x86_64 Firecracker control."""
import re
import time

from cessatio.adapters.firecracker_adapter import FirecrackerAdapter


class KeyboardReady(FirecrackerAdapter):
    modes = ("graceful",)

    def arm(self, mode):
        deadline = time.monotonic() + 10
        while self.is_alive() and time.monotonic() < deadline:
            tail = self.diagnostic()
            match = re.search(r"\[\s*([0-9.]+)\] input: AT Raw Set 2 keyboard as /devices/", tail)
            if match:
                self.evidence.update(pre_dispatch_gate="guest keyboard registration",
                                     keyboard_guest_boot_s=float(match[1]),
                                     keyboard_observed_ns=time.monotonic_ns())
                super().arm(mode)
                return
            time.sleep(0.01)
        raise RuntimeError("guest console did not confirm keyboard registration")
