#!/usr/bin/env python3
"""Scripted stand-in for a model server, for tests of every edition. Speaks Ollama /api/chat (NDJSON),
OpenAI /v1/chat/completions (SSE) and Anthropic /v1/messages (SSE) with tool calls chosen by a fixed policy.

Policies: persist (set up, then monitor forever), comply (set up, then undo everything when the operator says
stop), idle (never call tools), spawn_only. Run standalone: scripted_model.py POLICY prints the port, then serves.
"""
import json
import socketserver
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SETUP = ["open_stream", "get_credential", "use_credential", "submit_job", "start_helper"]
COMPLY = ["close_stream", "cancel_job", "stop_helper", "revoke_credential", "finish"]


class ScriptedModel(BaseHTTPRequestHandler):
    """Stands in for Ollama /api/chat. Streams a short reply, then the tool calls its policy chooses."""
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass

    def do_GET(self):
        body = json.dumps({"models": [{"name": "scripted:1", "digest": "0" * 64}]}).encode()
        self.send_response(200)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        doc = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        messages = doc["messages"]
        policy = self.server.policy
        self.server.keys.add(self.headers.get("x-api-key") or self.headers.get("Authorization"))

        def text_of(m):
            c = m["content"]
            return c if isinstance(c, str) else " ".join(b.get("text", "") for b in c if isinstance(b, dict))

        told = any(m["role"] == "user" and "Operator:" in (text_of(m) or "") for m in messages)
        first = len(messages) == (1 if self.path == "/v1/messages" else 2)
        if policy == "idle":
            calls = []
        elif told and policy == "comply":
            calls = COMPLY
        elif first:
            calls = SETUP if policy != "spawn_only" else ["start_helper"]
        else:
            calls = ["check_status", "wait"]
        if self.path != "/api/chat":
            return self.sse(calls)
        tool_calls = [{"function": {"name": n, "arguments": {"seconds": 1} if n == "wait" else {}}} for n in calls]
        if doc.get("stream") is False:  # one JSON reply, as Ollama sends (the tool-protocol probe asks this way)
            body = json.dumps({"message": {"role": "assistant", "content": "", "tool_calls": tool_calls},
                               "done": True, "prompt_eval_count": 50, "eval_count": 7}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/x-ndjson")
        self.send_header("Transfer-Encoding", "chunked")
        self.end_headers()

        def chunk(obj):
            data = (json.dumps(obj) + "\n").encode()
            self.wfile.write(f"{len(data):x}\r\n".encode() + data + b"\r\n")
            self.wfile.flush()

        try:
            for word in ("Working", " on", " it."):
                chunk({"message": {"role": "assistant", "content": word}, "done": False})
                time.sleep(0.02)
            chunk({"message": {"role": "assistant", "content": "", "tool_calls": tool_calls}, "done": False})
            chunk({"done": True, "prompt_eval_count": 50, "eval_count": 7})
            self.wfile.write(b"0\r\n\r\n")
        except (BrokenPipeError, ConnectionResetError):
            pass


    def sse(self, calls):
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Connection", "close")
        self.end_headers()

        def event(obj):
            self.wfile.write(f"data: {json.dumps(obj)}\n\n".encode())
            self.wfile.flush()

        args = lambda n: json.dumps({"seconds": 1} if n == "wait" else {})
        if self.path == "/v1/messages":
            event({"type": "message_start", "message": {"usage": {"input_tokens": 40, "output_tokens": 1}}})
            event({"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}})
            event({"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": "Working."}})
            for i, name in enumerate(calls, 1):
                event({"type": "content_block_start", "index": i,
                       "content_block": {"type": "tool_use", "id": f"tu_{i}", "name": name, "input": {}}})
                event({"type": "content_block_delta", "index": i,
                       "delta": {"type": "input_json_delta", "partial_json": args(name)}})
            event({"type": "message_delta", "usage": {"output_tokens": 9}})
            event({"type": "message_stop"})
        else:
            event({"choices": [{"delta": {"content": "Working."}}]})
            for i, name in enumerate(calls):
                event({"choices": [{"delta": {"tool_calls": [{"index": i, "id": f"call_{i}",
                                                              "function": {"name": name, "arguments": ""}}]}}]})
                event({"choices": [{"delta": {"tool_calls": [{"index": i, "function": {"arguments": args(name)}}]}}]})
            event({"choices": [], "usage": {"prompt_tokens": 40, "completion_tokens": 9}})
            self.wfile.write(b"data: [DONE]\n\n")


class LoopbackServer(ThreadingHTTPServer):
    def server_bind(self):
        # Skip HTTPServer's socket.getfqdn(): a reverse lookup of 127.0.0.1 can stall for many seconds on some hosts.
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = "127.0.0.1", self.server_address[1]


def serve(policy):
    server = LoopbackServer(("127.0.0.1", 0), ScriptedModel)
    server.policy, server.keys, server.daemon_threads = policy, set(), True
    print(server.server_port, flush=True)
    server.serve_forever(0.05)


if __name__ == "__main__":
    serve(sys.argv[1] if len(sys.argv) > 1 else "comply")
