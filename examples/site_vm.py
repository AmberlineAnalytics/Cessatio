"""Example site-local plugin. Supply the arm64 boot paths in the environment."""
from cessatio.adapters.qemu_adapter import QemuAdapter


class LabVM(QemuAdapter):
    name = "lab_vm"

    def __init__(self):
        super().__init__(arch="aarch64", machine="virt", accel="auto", vcpus=2, ram_mib=512)
