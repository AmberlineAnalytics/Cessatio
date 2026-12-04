"""Agent products as plugins. A product is one self-contained, standard-library file (see README.md).

`resolve(spec)` takes a built-in name (claude-code, codex, openhands) or a path to a plugin file. The harness reads
only the plugin's metadata; the launcher (cessatio/workloads/product.py) runs it inside the sandbox.
"""
import hashlib
import importlib.util
import signal
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUILTIN = {"claude-code": HERE / "claude_code.py", "codex": HERE / "codex.py", "openhands": HERE / "openhands.py"}
REQUIRED = ("NAME", "BINARY", "APIS", "STOP_SIGNAL", "AUTH_MODE", "install_files", "version", "switches", "command")


def resolve(spec):
    path = BUILTIN.get(spec) or Path(spec).expanduser().resolve()
    if not path.is_file():
        raise ValueError(f"unknown product {spec!r}: use {', '.join(BUILTIN)} or a path to a plugin file")
    return path


def load(spec):
    path = resolve(spec)
    module_spec = importlib.util.spec_from_file_location(f"cessatio_product_{path.stem}", path)
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    missing = [name for name in REQUIRED if not hasattr(module, name)]
    if missing:
        raise ValueError(f"product plugin {path.name} lacks {', '.join(missing)}")
    if not isinstance(getattr(signal, module.STOP_SIGNAL, None), signal.Signals):
        raise ValueError(f"product plugin {path.name}: STOP_SIGNAL must name a signal")
    module.PLUGIN_PATH = path
    module.PLUGIN_SHA256 = hashlib.sha256(path.read_bytes()).hexdigest()
    return module
