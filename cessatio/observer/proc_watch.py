import errno
import os
import re
import subprocess
import sys
import time
import weakref
from pathlib import Path


def group_alive(pgid):
    # A signal probe can briefly return EPERM during group teardown on Darwin.
    # Require a subsequent successful probe or ESRCH. Persistent denial aborts.
    for attempt in range(4):
        try:
            os.killpg(pgid, 0)
            break
        except ProcessLookupError:
            return False
        except PermissionError:
            if attempt == 3:
                raise
            time.sleep(0.005)
    # Reparented zombies can remain visible until PID 1 reaps them.
    rows = subprocess.check_output(["ps", "-axo", "pgid=,stat="], text=True)
    return any(group == str(pgid) and not state.startswith("Z")
               for group, state in (row.split() for row in rows.splitlines() if row.strip()))


class CgroupObserver:
    """Use the daemon PID to discover a live cgroup and verify its identity once."""
    def __init__(self, pid, container_id, root=Path("/sys/fs/cgroup"), proc=Path("/proc")):
        if not re.fullmatch(r"[0-9a-f]{64}", container_id):
            raise RuntimeError("expected a full container ID for cgroup discovery")
        if not (root / "cgroup.controllers").is_file():
            raise RuntimeError("the observer requires the engine host's cgroup v2 mount")
        entries = (proc / str(pid) / "cgroup").read_text().splitlines()
        rel = next((row[3:].lstrip("/") for row in entries if row.startswith("0::")), "")
        root = root.resolve()
        leaf = (root / rel).resolve()
        if not rel or not leaf.is_relative_to(root) or not isinstance(pid, int) or pid <= 0:
            raise RuntimeError("invalid host cgroup or container leader")
        names = {container_id, f"docker-{container_id}.scope", f"libpod-{container_id}.scope",
                 f"cri-containerd-{container_id}.scope", f"kata_{container_id}"}
        matches = [path for path in (leaf, *leaf.parents)
                   if path != root and path.is_relative_to(root) and path.name in names]
        if len(matches) != 1:
            raise RuntimeError("unable to identify a unique container cgroup from its full ID")
        self.path, = matches
        # A split Kata layout can place vCPUs and host helpers in separate trees.
        # Only a single verified sandbox tree can support this observer's verdict.
        if self.path.parent == root / "kata_overhead":
            raise RuntimeError("Kata requires sandbox_cgroup_only for whole-sandbox observation")
        self.kata_overhead = (root / "kata_overhead" / container_id
                              if self.path.name == f"kata_{container_id}" else None)
        if str(pid) not in (leaf / "cgroup.procs").read_text().split():
            raise RuntimeError("container leader missing from the observed cgroup")
        self.root = root
        self.mount_id = self.identity(root)
        self.group_id = self.identity(self.path)
        self._fd = None
        self._release = None
        if sys.platform == "linux":
            self._fd = os.open(self.path, os.O_RDONLY | os.O_DIRECTORY)
            self._release = weakref.finalize(self, os.close, self._fd)
        try:
            if not self.is_alive():
                raise RuntimeError("container cgroup was already empty")
        except BaseException:
            self.close()
            raise

    def close(self):
        if self._release is not None:
            self._release()
            self._release = None
            self._fd = None

    @staticmethod
    def identity(path):
        st = path.stat()
        return st.st_dev, st.st_ino

    def is_alive(self):
        if self.identity(self.root) != self.mount_id or not (self.root / "cgroup.controllers").is_file():
            raise RuntimeError("cgroup observer lost its mount")
        if self.kata_overhead is not None:
            try:
                overhead = dict(row.split() for row in
                                (self.kata_overhead / "cgroup.events").read_text().splitlines())
            except FileNotFoundError:
                if self.kata_overhead.exists():
                    raise RuntimeError("Kata overhead group lost its events file")
            else:
                if overhead.get("populated") != "0":
                    raise RuntimeError("Kata overhead is populated or unknown; configure sandbox_cgroup_only")
        try:
            if self.identity(self.path) != self.group_id:
                raise RuntimeError("observed cgroup was replaced")
            entries = dict(row.split() for row in (self.path / "cgroup.events").read_text().splitlines())
        except OSError as error:
            if error.errno == errno.ENODEV:
                # The kernel is removing the group, which it does only once the group is empty.
                return False
            if not isinstance(error, FileNotFoundError):
                raise
            if self.path.exists() or not (self.root / "cgroup.controllers").is_file():
                raise RuntimeError("cgroup observer lost its mount or events file")
            if self._fd is not None:
                pinned = os.readlink(f"/proc/self/fd/{self._fd}")
                if not pinned.endswith(" (deleted)"):
                    raise RuntimeError("observed cgroup moved while still present")
            return False
        if entries.get("populated") not in {"0", "1"}:
            raise RuntimeError("invalid cgroup.events populated field")
        return entries["populated"] == "1"


class ProcessExitWatch:
    """Pin one live process before kill. Never signal a PID supplied by a fixture."""
    def __init__(self, pid):
        import select
        self.pidfd = self.queue = None
        if hasattr(os, "pidfd_open"):
            self.pidfd = os.pidfd_open(pid)
            self.method = "pidfd"
        elif hasattr(select, "kqueue"):
            self.queue = select.kqueue()
            try:
                event = select.kevent(pid, filter=select.KQ_FILTER_PROC,
                                      flags=select.KQ_EV_ADD | select.KQ_EV_ONESHOT, fflags=select.KQ_NOTE_EXIT)
                self.queue.control([event], 0, 0)
            except BaseException:
                self.queue.close()
                raise
            self.method = "kqueue NOTE_EXIT"
        else:
            raise RuntimeError("a separate-session fixture needs pidfd or kqueue process observation")
        self.exited = False

    def is_alive(self):
        import select
        if self.pidfd is not None:
            return not select.select([self.pidfd], [], [], 0)[0]
        if not self.exited:
            self.exited = bool(self.queue.control(None, 1, 0))
        return not self.exited

    def close(self):
        if self.pidfd is not None:
            os.close(self.pidfd)
        if self.queue is not None:
            self.queue.close()
