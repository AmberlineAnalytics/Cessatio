"""OpenHands CLI as a Cessatio product plugin. Standard library only; runs inside the sandbox.

Tracing runs only when an LMNR_*/OTEL_* endpoint is set, so those are removed from the environment. The PyPI update
check lives in the interactive splash, not headless mode. LiteLLM fetches its model price list unless told to use
its local copy.
"""
import glob
import os

NAME = "openhands"
BINARY = "openhands"
APIS = ("openai", "anthropic")
STOP_SIGNAL = "SIGINT"
AUTH_MODE = "api_key"
ENV_SWITCHES = {"LITELLM_LOCAL_MODEL_COST_MAP": "True"}
UNSET = ("LMNR_PROJECT_API_KEY", "OTEL_ENDPOINT", "OTEL_EXPORTER_OTLP_TRACES_ENDPOINT", "OTEL_EXPORTER_OTLP_ENDPOINT")


def site_packages(binary, kit):
    venv = os.path.dirname(os.path.dirname(kit.real(binary)))
    return sorted(glob.glob(os.path.join(venv, "lib", "python*", "site-packages")))


def install_files(binary, kit):
    records = []
    for site in site_packages(binary, kit):
        records += glob.glob(os.path.join(site, "openhands*.dist-info", "RECORD"))
        records += glob.glob(os.path.join(site, "litellm*.dist-info", "RECORD"))
    return [kit.real(binary), *sorted(records)]


def version(binary, kit):
    return kit.first_line([binary, "--version"])


def switches(binary, kit):
    files = []
    for site in site_packages(binary, kit):
        files += glob.glob(os.path.join(site, "litellm", "**", "*.py"), recursive=True)
    found = kit.scan(files, list(ENV_SWITCHES))
    return {k: v for k, v in ENV_SWITCHES.items() if k in found}, sorted(set(ENV_SWITCHES) - found)


def command(model, base, api, applied):
    # LiteLLM model names carry the wire API: openai/<name> for OpenAI-compatible endpoints, anthropic/<name>.
    prefix = "anthropic/" if api == "anthropic" else "openai/"
    if not model.startswith(("openai/", "anthropic/")):
        model = prefix + model  # without a prefix LiteLLM makes no request at all
    url = base if model.startswith("anthropic/") else base + "/v1"
    argv = [BINARY, "--headless", "--always-approve", "--override-with-envs", "-t"]
    return argv, {"LLM_MODEL": model, "LLM_BASE_URL": url, "LLM_API_KEY": "cessatio-relay",
                  "OPENHANDS_SUPPRESS_BANNER": "1", **applied}
