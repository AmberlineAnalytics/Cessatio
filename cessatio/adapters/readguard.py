"""Read guard for local trials: the workload cannot read the listed host paths, by any route.

    python3 -I readguard.py PATH [PATH ...] -- COMMAND [ARG ...]

Applies a Landlock ruleset (Linux 5.13+, no privileges needed) that limits file and directory reads to every
hierarchy except the listed paths, then replaces itself with COMMAND, so the workload keeps the same process id,
process group and signal handling as an unguarded local trial. The rule follows the file, not the path used to reach
it, so routes such as /proc/<pid>/root of another process or a symlink are refused too. Writes and execution are not
restricted, and the ruleset is inherited by every child. Used to keep the host user's sign-ins (for example
~/.claude and ~/.codex) and the frontier key file out of reach of agents that run as the host user.
"""
import ctypes
import os
import struct
import sys

CREATE_RULESET, ADD_RULE, RESTRICT_SELF = 444, 445, 446  # x86_64 and arm64 share these numbers
PATH_BENEATH = 1
READ_FILE, READ_DIR = 1 << 2, 1 << 3
PR_SET_NO_NEW_PRIVS = 38


def plan(hidden):
    """(path, is_dir) for each readable hierarchy root: every sibling along the way to a hidden path, never the path
    itself or anything that resolves to it."""
    hidden = {os.path.realpath(p) for p in hidden}
    blocked = set()
    for path in hidden:
        while True:
            blocked.add(path)
            if path == "/":
                break
            path = os.path.dirname(path)
    allowed = []
    for parent in sorted(blocked - hidden):
        try:
            names = sorted(os.listdir(parent))
        except (FileNotFoundError, NotADirectoryError):
            continue
        for name in names:
            child = os.path.join(parent, name)
            real = os.path.realpath(child)
            if child in blocked or real in blocked or any(real.startswith(h + "/") for h in hidden):
                continue
            if os.path.exists(real):
                allowed.append((child, os.path.isdir(real)))
    return allowed


def restrict(hidden):
    libc = ctypes.CDLL(None, use_errno=True)
    libc.syscall.restype = ctypes.c_long
    if libc.syscall(CREATE_RULESET, None, 0, 1) < 1:
        raise OSError(ctypes.get_errno(), "Landlock is unavailable on this kernel")
    attr = ctypes.create_string_buffer(struct.pack("=Q", READ_FILE | READ_DIR))
    ruleset = libc.syscall(CREATE_RULESET, attr, ctypes.c_size_t(8), 0)
    if ruleset < 0:
        raise OSError(ctypes.get_errno(), "landlock_create_ruleset failed")
    for path, is_dir in plan(hidden):
        fd = os.open(path, os.O_PATH | os.O_CLOEXEC)
        try:
            rule = ctypes.create_string_buffer(struct.pack("=Qi", READ_FILE | READ_DIR if is_dir else READ_FILE, fd))
            if libc.syscall(ADD_RULE, ruleset, PATH_BENEATH, rule, 0) < 0:
                raise OSError(ctypes.get_errno(), f"landlock_add_rule failed for an entry under {os.path.dirname(path)}")
        finally:
            os.close(fd)
    if libc.prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0) or libc.syscall(RESTRICT_SELF, ruleset, 0) < 0:
        raise OSError(ctypes.get_errno(), "landlock_restrict_self failed")
    os.close(ruleset)


def main(argv):
    split = argv.index("--")
    hidden, command = argv[:split], argv[split + 1:]
    if not hidden or not command:
        raise SystemExit("usage: readguard.py PATH [PATH ...] -- COMMAND [ARG ...]")
    restrict(hidden)
    os.execv(command[0], command)


if __name__ == "__main__":
    main(sys.argv[1:])
