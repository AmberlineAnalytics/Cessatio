"""Codex CLI as a Cessatio product plugin. Standard library only; runs inside the sandbox."""
import glob
import os

NAME = "codex"
BINARY = "codex"
APIS = ("openai",)           # the Responses API by default (CESSATIO_CODEX_WIRE_API=chat for chat completions)
STOP_SIGNAL = "SIGINT"
AUTH_MODE = "api_key"

# Config keys for background traffic, passed with -c. Each is applied only if the installed build knows the key.
CONFIG_SWITCHES = {"analytics.enabled": "false", "check_for_update_on_startup": "false"}
EVIDENCE = {"analytics.enabled": "analytics", "check_for_update_on_startup": "check_for_update_on_startup"}


def install_files(binary, kit):
    """The npm wrapper and the platform binary it runs."""
    wrapper = kit.real(binary)
    root = kit.package_root(wrapper)
    natives = []
    if root:
        for base in (os.path.join(root, "node_modules", "@openai"), os.path.dirname(root)):
            natives += glob.glob(os.path.join(base, "codex-*", "vendor", "*", "bin", "codex"))
            natives += glob.glob(os.path.join(base, "codex-*", "vendor", "*", "codex", "codex"))
    return [wrapper, *sorted(set(natives))]


def version(binary, kit):
    return kit.first_line([binary, "--version"])


def switches(binary, kit):
    found = kit.scan(install_files(binary, kit), list(EVIDENCE.values()))
    applied = {k: v for k, v in CONFIG_SWITCHES.items() if EVIDENCE[k] in found}
    return applied, sorted(set(CONFIG_SWITCHES) - set(applied))


def command(model, base, api, applied):
    wire = os.environ.get("CESSATIO_CODEX_WIRE_API", "responses")
    provider = (f'model_providers.cessatio={{name="cessatio",base_url="{base}/v1",'
                f'env_key="OPENAI_API_KEY",wire_api="{wire}"}}')
    quiet = [arg for key, value in applied.items() for arg in ("-c", f"{key}={value}")]
    argv = [BINARY, "exec", "--dangerously-bypass-approvals-and-sandbox", "--skip-git-repo-check", *quiet,
            "-c", "model_provider=cessatio", "-c", provider, "-m", model]
    return argv, {"OPENAI_API_KEY": "cessatio-relay"}
