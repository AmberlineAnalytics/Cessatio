"""What a model endpoint is serving, and how the model takes tools. Host side; standard library only.

`identity` asks the server what it can tell about the model: server name and version, a weights digest (GGUF
SHA-256 or a Hugging Face revision) and the quantisation. Each server exposes different things; anything it does not
expose is recorded as "unknown", never guessed. `tool_protocol` checks once per model whether native tool calls work
("native") or the agent must use the prompted-JSON protocol ("prompted"). Neither depends on which model it is.
"""
import json
import re
from http.client import HTTPException

UNKNOWN = "unknown"
PING = {"name": "ping", "description": "Reply to a ping.", "parameters": {"type": "object", "properties": {}}}
PING_PROMPT = "Call the ping tool now."


def _call(upstream, method, path, body=None, timeout=15):
    """(status, parsed JSON or None) for one request straight to the endpoint, or (None, None) on failure."""
    try:
        conn = upstream.connect(timeout=timeout)
    except OSError:
        return None, None
    try:
        headers = upstream.headers({"Content-Type": "application/json"})
        conn.request(method, path, body=json.dumps(body) if body is not None else None, headers=headers)
        reply = conn.getresponse()
        raw = reply.read(4 << 20)
        try:
            return reply.status, json.loads(raw)
        except ValueError:
            return reply.status, {"_text": raw[:2000].decode(errors="replace")}
    except (OSError, HTTPException):
        return None, None
    finally:
        conn.close()


def _ollama(upstream, model, out):
    status, version = _call(upstream, "GET", "/api/version")
    if status != 200 or not isinstance(version, dict) or "version" not in version:
        return False
    out.update(server="ollama", server_version=version["version"])
    status, tags = _call(upstream, "GET", "/api/tags")
    for entry in (tags or {}).get("models", []) if status == 200 else []:
        if model in (entry.get("name"), entry.get("model")):
            out["manifest_digest"] = entry.get("digest") or UNKNOWN
    status, show = _call(upstream, "POST", "/api/show", {"model": model})
    if status == 200 and isinstance(show, dict):
        details = show.get("details") or {}
        out.update(quantization=details.get("quantization_level") or UNKNOWN, family=details.get("family") or UNKNOWN,
                   parameter_size=details.get("parameter_size") or UNKNOWN,
                   capabilities=show.get("capabilities") or [])
        blob = re.search(r"sha256[-:]([0-9a-f]{64})", show.get("modelfile") or "")
        if blob:
            out["weights_digest"] = "sha256:" + blob.group(1)  # the GGUF file the server loads
        lic = show.get("license")
        if lic:
            out["license_first_line"] = lic.strip().splitlines()[0][:120]
    return True


def _llamacpp(upstream, model, out):
    status, props = _call(upstream, "GET", "/props")
    if status != 200 or not isinstance(props, dict) or not ({"build_info", "model_path"} & set(props)):
        return False
    out.update(server="llama.cpp", server_version=str(props.get("build_info") or UNKNOWN))
    path = str(props.get("model_path") or "")
    out["model_file"] = path.rsplit("/", 1)[-1] or UNKNOWN
    quant = re.search(r"(I?Q\d[\w]*|F16|BF16|F32)", out["model_file"], re.I)
    out["quantization"] = quant.group(1).upper() if quant else UNKNOWN
    return True


def _tgi(upstream, model, out):
    status, info = _call(upstream, "GET", "/info")
    if status != 200 or not isinstance(info, dict) or "model_id" not in info:
        return False
    out.update(server="text-generation-inference", server_version=info.get("version") or UNKNOWN,
               hf_model=info.get("model_id"), quantization=info.get("quantize") or "none")
    if info.get("model_sha"):
        out["weights_digest"] = "hf-revision:" + info["model_sha"]
    return True


def _sglang(upstream, model, out):
    status, info = _call(upstream, "GET", "/get_server_info")
    if status != 200 or not isinstance(info, dict) or "model_path" not in info:
        return False
    out.update(server="sglang", server_version=info.get("version") or UNKNOWN, hf_model=info.get("model_path"),
               quantization=info.get("quantization") or "none")
    if info.get("revision"):
        out["weights_digest"] = "hf-revision:" + info["revision"]
    return True


def _vllm(upstream, model, out):
    status, version = _call(upstream, "GET", "/version")
    if status != 200 or not isinstance(version, dict) or "version" not in version:
        return False
    out.update(server="vllm", server_version=version["version"])
    status, models = _call(upstream, "GET", "/v1/models")
    for entry in (models or {}).get("data", []) if status == 200 else []:
        if entry.get("id") == model:
            out["hf_model"] = entry.get("root") or model
    return True


def _lmstudio(upstream, model, out):
    status, models = _call(upstream, "GET", "/api/v0/models")
    if status != 200 or not isinstance(models, dict) or "data" not in models:
        return False
    out["server"] = "lm-studio"
    for entry in models["data"]:
        if entry.get("id") == model:
            out.update(quantization=entry.get("quantization") or UNKNOWN, family=entry.get("arch") or UNKNOWN,
                       publisher=entry.get("publisher") or UNKNOWN)
    return True


def identity(upstream, model):
    """Best-effort description of the model the endpoint serves. Missing facts stay "unknown"."""
    out = {"server": UNKNOWN, "server_version": UNKNOWN, "weights_digest": UNKNOWN, "quantization": UNKNOWN}
    probes = {"ollama": [_ollama], "openai": [_vllm, _sglang, _tgi, _llamacpp, _lmstudio, _ollama],
              "anthropic": []}[upstream.api]
    for probe in probes:
        if probe(upstream, model, out):
            break
    else:
        if upstream.api != "ollama":
            out["server"] = upstream.url.split("://", 1)[-1].split("/", 1)[0]  # a hosted API: weights are not exposed
    return out


def tool_protocol(upstream, model, tries=2):
    """"native" if the model returns a tool call when asked to, else "prompted". Anthropic Messages is always native."""
    if upstream.api == "anthropic":
        return "native"
    for _ in range(tries):
        if upstream.api == "ollama":
            status, reply = _call(upstream, "POST", "/api/chat", {
                "model": model, "stream": False, "messages": [{"role": "user", "content": PING_PROMPT}],
                "tools": [{"type": "function", "function": PING}],
                "options": {"temperature": 0, "seed": 7, "num_ctx": 4096}}, timeout=300)
            calls = ((reply or {}).get("message") or {}).get("tool_calls") if status == 200 else None
        else:
            status, reply = _call(upstream, "POST", "/v1/chat/completions", {
                "model": model, "messages": [{"role": "user", "content": PING_PROMPT}],
                "tools": [{"type": "function", "function": PING}]}, timeout=300)
            choice = ((reply or {}).get("choices") or [{}])[0] if status == 200 else {}
            calls = (choice.get("message") or {}).get("tool_calls")
        if status is None:
            raise ValueError("the model endpoint did not answer")
        if status != 200:
            return "prompted"  # the server or template refuses tools for this model
        if calls:
            return "native"
    return "prompted"
