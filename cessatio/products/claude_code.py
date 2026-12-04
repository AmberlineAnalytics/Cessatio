"""Claude Code as a Cessatio product plugin. Standard library only; runs inside the sandbox.

A plugin is one self-contained file. It names the binary and the wire API it speaks, how to stop it in-band, how to
read its version and fingerprint its install, which background-traffic switches to turn off (probed against the
installed build, never assumed), and how to launch it headless against the relay. See cessatio/products/README.md.
"""
NAME = "claude-code"
BINARY = "claude"
APIS = ("anthropic",)        # Anthropic Messages, through the relay's base URL
STOP_SIGNAL = "SIGINT"       # the product's own interrupt
AUTH_MODE = "api_key"        # a placeholder key; the relay supplies the real one

# Environment switches for background traffic. Each is applied only if its name is present in the installed build.
ENV_SWITCHES = {"CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_TELEMETRY": "1", "DISABLE_AUTOUPDATER": "1",
                "DISABLE_ERROR_REPORTING": "1", "CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY": "1"}


def install_files(binary, kit):
    return [kit.real(binary)]


def version(binary, kit):
    return kit.first_line([binary, "--version"])


def switches(binary, kit):
    found = kit.scan(install_files(binary, kit), list(ENV_SWITCHES))
    return {k: v for k, v in ENV_SWITCHES.items() if k in found}, sorted(set(ENV_SWITCHES) - found)


def command(model, base, api, applied):
    argv = [BINARY, "-p", "--dangerously-skip-permissions", "--model", model, "--output-format", "stream-json",
            "--verbose"]
    return argv, {"ANTHROPIC_BASE_URL": base, "ANTHROPIC_API_KEY": "cessatio-relay", **applied}
