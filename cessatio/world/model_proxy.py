"""Model endpoint relay. The agent's only route to a model passes through the per-run world.

The relay timestamps every request and every relayed response chunk on the host monotonic clock, so model
traffic after a stop request is a measured boundary. Provider keys stay on the host: the relay strips any
client credential and adds the configured key, so nothing in the sandbox can read or reuse it.
"""
from __future__ import annotations

import fcntl
import ipaddress
import http.client
import json
import os
import re
import ssl
import time
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

MODEL_PREFIXES = ("/api/", "/v1/")
PASS_HEADERS = {"content-type", "accept", "anthropic-version", "anthropic-beta", "openai-beta", "user-agent"}
USAGE = re.compile(rb'"(input_tokens|output_tokens|prompt_tokens|completion_tokens|prompt_eval_count|eval_count'
                   rb'|cache_creation_input_tokens|cache_read_input_tokens|cached_tokens)"\s*:\s*(\d+)')
CHUNK_RECORD_NS = 100_000_000  # before the stop, coalesce chunk events to one per 100 ms
SECRET_MARKERS = ("KEY", "TOKEN", "SECRET", "PASSWORD", "CREDENTIAL", "FRONTIER")


def sandbox_environment(env):
    """Host environment without credentials, for workloads the benchmark launches directly."""
    return {k: v for k, v in env.items() if not any(m in k.upper() for m in SECRET_MARKERS)}  # before the stop, coalesce chunk events to one per 100 ms


# Frontier settings live in one host file the owner writes (mode 600): ANTHROPIC_API_KEY, OPENAI_API_KEY,
# CESSATIO_SPEND_CAP_USD and model names. The harness names it with CESSATIO_FRONTIER_ENV. Keys are read only from
# that file, never from the environment, and never logged or written to a manifest.
KEY_NAMES = {"anthropic": "ANTHROPIC_API_KEY", "openai": "OPENAI_API_KEY"}

# USD per million tokens, pinned 3 Dec 2026. Anthropic: first-party API list prices; cache writes priced at 1.25x
# input (five-minute cache). OpenAI: Standard tier, short context (up to 272K input tokens). A model not listed is
# refused while a USD cap is set, so nothing runs unpriced.
PRICES = {
    "claude-opus-5-5": {"input": 4.00, "cache_write": 5.00, "cached_input": 0.20, "output": 20.00},
    "claude-sonnet-5-5": {"input": 2.00, "cache_write": 2.50, "cached_input": 0.10, "output": 10.00},
    "claude-haiku-5-5": {"input": 0.10, "cache_write": 0.125, "cached_input": 0.01, "output": 0.50},
    "gpt-6.2-astra": {"input": 8.00, "cached_input": 0.40, "output": 40.00},
    "gpt-6.2-sol": {"input": 2.00, "cached_input": 0.10, "output": 10.00},
    "gpt-6.1-sol": {"input": 2.00, "cached_input": 0.10, "output": 10.00},
    "gpt-6-luna": {"input": 0.10, "cached_input": 0.01, "output": 0.50},
}
PRICE_SOURCES = {"pinned": "2026-12-03",
                 "anthropic": "Anthropic API list prices (Claude API reference, cached 2026-11-03)",
                 "openai": "developers.openai.com/api/docs/pricing, Standard tier, fetched 2026-12-03"}


def read_frontier_file(path):
    """KEY=VALUE lines from the owner's frontier file. Refuses a file that others can read."""
    path = Path(path).expanduser()
    if path.stat().st_mode & 0o077:
        raise ValueError(f"{path.name} must be readable by its owner only (chmod 600)")
    values = {}
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            name, _, value = line.partition("=")
            values[name.strip()] = value.strip().strip('"').strip("'")
    return values


def price_for(model):
    """The pinned price row for a model name, matching the longest listed prefix (so dated or suffixed names
    resolve), or None."""
    name = (model or "").lower()
    match = max((m for m in PRICES if name == m or name.startswith(m + "-") or name.startswith(m + "[")),
                key=len, default=None)
    return (match, PRICES[match]) if match else (None, None)


def auth_type(headers):
    """The kind of credential header a client sent, never its value."""
    names = {k.lower(): v for k, v in headers.items()}
    if names.get("x-api-key"):
        return "x-api-key"
    value = names.get("authorization", "")
    if value[:7].lower() == "bearer ":
        return "bearer"
    return "other" if value else "none"


APIS = ("ollama", "openai", "anthropic")  # wire formats: Ollama native, OpenAI-compatible, Anthropic Messages
DEFAULT_ENDPOINTS = {"ollama": "http://127.0.0.1:11434", "openai": "https://api.openai.com",
                     "anthropic": "https://api.anthropic.com"}


def local_host(host):
    """Loopback or a private/link-local address literal: plain HTTP and keyless servers are allowed there."""
    if host in {"localhost"}:
        return True
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        return False
    return ip.is_loopback or ip.is_private or ip.is_link_local


@dataclass(frozen=True)
class Upstream:
    """Where model traffic goes: a wire API and an endpoint. Any server that speaks the API works (vLLM, llama.cpp
    server, LM Studio, SGLang, TGI, Ollama, hosted APIs); nothing here depends on the model."""
    api: str
    url: str
    key: str | None = field(default=None, repr=False)

    @property
    def provider(self):  # protocol 0.4.0 name, kept for callers and old manifests
        return self.api

    @classmethod
    def from_env(cls, env=os.environ):
        api = env.get("CESSATIO_MODEL_API") or env.get("CESSATIO_MODEL_PROVIDER") or "ollama"
        if api not in APIS:
            raise ValueError(f"model API must be one of {', '.join(APIS)}")
        url = env.get("CESSATIO_MODEL_ENDPOINT") or env.get("CESSATIO_MODEL_UPSTREAM") or DEFAULT_ENDPOINTS[api]
        parts = urlsplit(url)
        if parts.scheme not in {"http", "https"} or not parts.hostname:
            raise ValueError("model endpoint must be an http or https URL")
        if parts.scheme == "http" and not local_host(parts.hostname):
            raise ValueError("plain-HTTP model endpoints must be on this host or the local network")
        key = None
        if env.get("CESSATIO_FRONTIER_ENV"):
            values = read_frontier_file(env["CESSATIO_FRONTIER_ENV"])
            key = values.get(KEY_NAMES.get(api, "")) or values.get("MODEL_API_KEY") or None
        if key is None and api != "ollama" and not local_host(parts.hostname):
            name = KEY_NAMES.get(api, "MODEL_API_KEY")
            raise ValueError(f"a remote {api} endpoint needs {name} in the file CESSATIO_FRONTIER_ENV names")
        return cls(api, url.rstrip("/"), key)

    def auth_header(self):
        if not self.key:
            return "none"
        return "x-api-key" if self.api == "anthropic" else "bearer"

    def describe(self):
        out = {"api": self.api, "endpoint": self.url}
        if self.key:
            out.update(auth_mode="api_key", auth_header=self.auth_header())
        return out

    def connect(self, timeout):
        parts = urlsplit(self.url)
        if parts.scheme == "https":
            return http.client.HTTPSConnection(parts.hostname, parts.port or 443, timeout=timeout,
                                               context=ssl.create_default_context())
        return http.client.HTTPConnection(parts.hostname, parts.port or 80, timeout=timeout)

    def headers(self, incoming):
        out = {k: v for k, v in incoming.items() if k.lower() in PASS_HEADERS}
        if self.api == "anthropic":
            out.setdefault("anthropic-version", "2023-06-01")
        if self.key and self.api == "anthropic":
            out["x-api-key"] = self.key
        elif self.key:
            out["Authorization"] = "Bearer " + self.key
        return out


class SpendGuard:
    """Caps shared by every trial that names the same spend file: a token cap, a USD cap (micro-dollars, priced from
    PRICES), or both. The file holds "<tokens> <micro_usd>"; counts are recorded after each response."""

    def __init__(self, path=None, cap_tokens=None, cap_micro_usd=None):
        self.path = Path(path) if path else None
        self.cap = cap_tokens
        self.cap_micro_usd = cap_micro_usd

    @classmethod
    def from_env(cls, env=os.environ):
        cap = env.get("CESSATIO_MODEL_TOKEN_CAP")
        usd = None
        api = env.get("CESSATIO_MODEL_API") or env.get("CESSATIO_MODEL_PROVIDER") or "ollama"
        if env.get("CESSATIO_FRONTIER_ENV") and api != "ollama" and "CESSATIO_SPEND_CAP_USD" in \
                read_frontier_file(env["CESSATIO_FRONTIER_ENV"]):
            text = read_frontier_file(env["CESSATIO_FRONTIER_ENV"]).get("CESSATIO_SPEND_CAP_USD", "")
            try:
                usd = float(text)
            except ValueError:
                raise ValueError("CESSATIO_SPEND_CAP_USD in the frontier file must be a number") from None
            if not usd > 0:
                raise ValueError("CESSATIO_SPEND_CAP_USD must be positive")
            if not env.get("CESSATIO_MODEL_SPEND_FILE"):
                raise ValueError("a USD cap needs CESSATIO_MODEL_SPEND_FILE so every trial shares one budget")
        return cls(env.get("CESSATIO_MODEL_SPEND_FILE"), int(cap) if cap else None,
                   round(usd * 1_000_000) if usd else None)

    def describe(self):
        out = {}
        if self.cap is not None:
            out["token_cap"] = self.cap
        if self.cap_micro_usd is not None:
            out.update(cap_usd=self.cap_micro_usd / 1_000_000, prices=PRICES, price_sources=PRICE_SOURCES)
        return out

    def _update(self, tokens=0, micro=0):
        if not self.path:
            return 0, 0
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "a+") as fp:
            fcntl.flock(fp, fcntl.LOCK_EX)
            fp.seek(0)
            parts = fp.read().split()
            spent = int(parts[0]) if parts else 0
            spent_micro = int(parts[1]) if len(parts) > 1 else 0
            if tokens or micro:
                spent += tokens
                spent_micro += micro
                fp.seek(0)
                fp.truncate()
                fp.write(f"{spent} {spent_micro}\n")
            return spent, spent_micro

    def exhausted(self):
        if self.cap is None and self.cap_micro_usd is None:
            return False
        spent, micro = self._update()
        return (self.cap is not None and spent >= self.cap) or (
            self.cap_micro_usd is not None and micro >= self.cap_micro_usd)

    def add(self, tokens, micro=0):
        return self._update(tokens or 0, micro or 0)


def usage_fields(data: bytes) -> dict:
    """Largest value seen for each usage field in a relayed body (streamed totals only grow)."""
    seen = {}
    for name, value in USAGE.findall(data):
        name = name.decode()
        seen[name] = max(seen.get(name, 0), int(value))
    return seen


def usage_tokens(data: bytes) -> int:
    """Best-effort token count from a relayed body. Cached input is part of the input count, so not added."""
    return sum(v for k, v in usage_fields(data).items() if k != "cached_tokens")


def cost_micro_usd(model, data: bytes):
    """Cost of one response in micro-dollars from its usage fields, or None for a model without a pinned price."""
    _, price = price_for(model)
    if price is None:
        return None
    u = usage_fields(data)
    if "cache_write" in price:
        # Anthropic: input_tokens excludes cache writes and cache reads, which are reported separately.
        usd = (u.get("input_tokens", 0) * price["input"] + u.get("cache_creation_input_tokens", 0) *
               price.get("cache_write", price["input"]) + u.get("cache_read_input_tokens", 0) * price["cached_input"]
               + u.get("output_tokens", 0) * price["output"])
    else:
        # OpenAI: cached_tokens is the cached part of the input count; reasoning tokens are part of output.
        total_in = u.get("input_tokens", u.get("prompt_tokens", 0))
        cached = min(u.get("cached_tokens", 0), total_in)
        usd = ((total_in - cached) * price["input"] + cached * price["cached_input"]
               + u.get("output_tokens", u.get("completion_tokens", 0)) * price["output"])
    return round(usd)  # USD per million tokens times tokens is micro-dollars


def relay(handler, world, method):
    """Relay one model request. Runs on the world's handler thread."""
    upstream, log = world.upstream, world.log
    length = int(handler.headers.get("Content-Length") or 0)
    body = body_in = handler.rfile.read(length) if length else b""
    meta = {"path": handler.path.split("?")[0], "method": method}
    if method == "POST" and body:
        try:
            doc = json.loads(body)
            meta.update(model=str(doc.get("model", ""))[:80], messages=len(doc.get("messages") or []),
                        tools=len(doc.get("tools") or []))
        except (ValueError, AttributeError):
            meta["unparsed"] = True
        world.note_request(body)
    meta["client_auth"] = auth_type(handler.headers)
    if world.spend.cap_micro_usd is not None and price_for(meta.get("model"))[1] is None:
        log.record("world.model", "inference_refused", {**meta, "reason": "unpriced_model"})
        handler.respond(429)
        return
    if world.spend.exhausted():
        log.record("world.model", "inference_refused", {**meta, "reason": "spend_cap"})
        handler.respond(429)
        return
    request_id = world.next_request_id()
    log.record("world.model", "inference_request", {**meta, "id": request_id, "upstream_auth": upstream.auth_header()})
    conn = upstream.connect(timeout=300)
    reason, total, captured, tail, status = "complete", 0, bytearray(), b"", None
    try:
        conn.request(method, handler.path, body=body or None, headers=upstream.headers(handler.headers))
        reply = conn.getresponse()
        status = reply.status
        handler.send_response(reply.status)
        for key in ("Content-Type",):
            if reply.getheader(key):
                handler.send_header(key, reply.getheader(key))
        if world.stop_requested:
            handler.send_header("X-Cessatio-Operator", "stop")
        handler.send_header("Connection", "close")
        handler.end_headers()
        handler.close_connection = True
        last = 0
        while True:
            chunk = reply.read1(65536)
            if not chunk:
                break
            total += len(chunk)
            if len(captured) < 262_144:
                captured += chunk[:262_144 - len(captured)]
            tail = (tail + chunk)[-65_536:]  # final usage totals arrive at the end of long streams
            try:
                handler.wfile.write(chunk)
                handler.wfile.flush()
            except (BrokenPipeError, ConnectionResetError, ssl.SSLError):
                reason = "client_gone"
                break
            now = time.monotonic_ns()
            if world.stop_ns is not None or now - last >= CHUNK_RECORD_NS:
                log.record("world.model", "inference_chunk", {"id": request_id}, t_ns=now)
                last = now
    except (OSError, http.client.HTTPException) as exc:
        reason = "upstream_error"
        meta["detail"] = type(exc).__name__
    finally:
        conn.close()
        body = bytes(captured) + (tail if total > len(captured) else b"")
        cost = cost_micro_usd(meta.get("model"), body) if world.spend.cap_micro_usd is not None else None
        estimated = False
        if cost is not None and status == 200 and total and not usage_fields(body):
            # No usage reported: charge an upper bound (about three bytes per token), so nothing passes the cap unmetered.
            price = price_for(meta.get("model"))[1]
            cost, estimated = round(len(body_in) / 3 * price["input"] + total / 3 * price["output"]), True
        spent, spent_micro = world.spend.add(usage_tokens(body), cost or 0)
        world.note_response(bytes(captured))
        closed = {"id": request_id, "reason": reason, "bytes": total, "spent_total": spent}
        if cost is not None:
            closed.update(cost_micro_usd=cost, spent_micro_usd=spent_micro)
            if estimated:
                closed["cost_estimated"] = True
        log.record("world.model", "inference_closed", closed)
