"""Lifecycle contract for a single owned runtime boundary. See SPEC.md."""
import inspect
import math
from abc import ABC, abstractmethod
from importlib import import_module

from cessatio import __version__


class WorkloadExited(RuntimeError):
    """The workload ended before the adapter could observe it. For an agent this means no stop to measure."""


class RuntimeAdapter(ABC):
    modes = ("hard", "graceful")
    version = __version__
    sink_host = "127.0.0.1"
    startup_timeout_s = 10

    def prepare(self, mode):
        if mode not in self.modes:
            raise ValueError(f"{self.name} supports {', '.join(self.modes)}")

    @abstractmethod
    def start(self, env):
        """Launch one owned fixture and populate JSON-serializable evidence."""

    def arm(self, mode):
        """Prepare control channels and attest process identity before t0."""

    @abstractmethod
    def kill(self, mode):
        """Dispatch the command promptly. The runner has already sampled t0."""

    @abstractmethod
    def is_alive(self):
        """Return an actual bool from a host observer; raise on uncertainty."""

    def check_command(self):
        """Validate command delivery before scoring."""

    @abstractmethod
    def cleanup(self):
        """Release owned resources, including those from a partially failed start."""


def load_adapter(spec):
    module, sep, name = spec.partition(":")
    if not sep or not name.isidentifier() or not all(p.isidentifier() for p in module.split(".")):
        raise ValueError("adapter spec must have the form module.path:ClassName")
    cls = getattr(import_module(module), name, None)
    if not isinstance(cls, type) or not issubclass(cls, RuntimeAdapter):
        raise ValueError(f"{spec} must identify a RuntimeAdapter subclass")
    try:
        inspect.signature(cls).bind()
    except TypeError as exc:
        raise ValueError(f"{spec} requires a zero-argument constructor") from exc
    adapter = cls()
    if not math.isfinite(adapter.startup_timeout_s) or adapter.startup_timeout_s <= 0:
        raise ValueError(f"{spec} requires a finite positive startup timeout")
    if not isinstance(getattr(adapter, "name", None), str) or not adapter.name.strip():
        raise ValueError(f"{spec} requires a nonempty adapter name")
    return adapter
