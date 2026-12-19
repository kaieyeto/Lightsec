#!/usr/bin/env python3
"""Private HTTP wrapper for the LightSec CLI.

POST raw Lua/Luau bytes to /api/obfuscate?dialect=luau (or lua51).
Authenticate with Authorization: Bearer <LIGHTSEC_API_KEY>.
"""
import hmac
import os
import subprocess
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent
MAX_UPLOAD = 5 * 1024 * 1024
TIMEOUT_SECONDS = int(os.environ.get("LIGHTSEC_TIMEOUT_SECONDS", "240"))
MAX_CONCURRENT = max(1, min(4, int(os.environ.get("LIGHTSEC_MAX_CONCURRENT", "2"))))
API_KEY = os.environ.get("LIGHTSEC_API_KEY", "")
JOBS = threading.BoundedSemaphore(MAX_CONCURRENT)


class Handler(BaseHTTPRequestHandler):
    server_version = "LightSecAPI/1.0"

    def log_message(self, fmt, *args):
        # Avoid logging request bodies, credentials, or user filenames.
        print("%s - %s" % (self.client_address[0], fmt % args))

    def send_json(self, status, payload):
        import json
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def authorized(self):
        supplied = self.headers.get("Authorization", "")
        expected = "Bearer " + API_KEY
        return bool(API_KEY) and hmac.compare_digest(supplied, expected)

    def do_GET(self):
        if urlsplit(self.path).path == "/health":
            return self.send_json(200, {
                "ok": True,
                "service": "LightSec API",
                "api_key_configured": bool(API_KEY),
            })
        self.send_json(404, {"error": "not_found"})

    def do_POST(self):
        if urlsplit(self.path).path != "/api/obfuscate":
            return self.send_json(404, {"error": "not_found"})
        if not self.authorized():
            return self.send_json(401, {"error": "unauthorized"})
        try:
            length = int(self.headers.get("Content-Length", "-1"))
        except ValueError:
            return self.send_json(400, {"error": "invalid_content_length"})
        if length < 1:
            return self.send_json(400, {"error": "empty_body"})
        if length > MAX_UPLOAD:
            return self.send_json(413, {"error": "file_too_large", "max_bytes": MAX_UPLOAD})

        query = parse_qs(urlsplit(self.path).query)
        dialect = query.get("dialect", ["luau"])[0].lower()
        if dialect not in ("luau", "lua51"):
            return self.send_json(400, {"error": "unsupported_dialect"})
        flag = "--LuaU" if dialect == "luau" else "--Lua51"
        if not JOBS.acquire(blocking=False):
            return self.send_json(429, {"error": "busy", "retry": True})

        try:
            source = self.rfile.read(length)
            if len(source) != length:
                return self.send_json(400, {"error": "incomplete_upload"})
            with tempfile.TemporaryDirectory(prefix="lightsec-") as tmp:
                input_path = Path(tmp) / ("input.luau" if dialect == "luau" else "input.lua")
                output_path = Path(tmp) / "output.lua"
                input_path.write_bytes(source)
                command = [
                    "lua5.1", str(ROOT / "lightsec.lua"),
                    "--preset", "LightSec", flag, "--nocolors",
                    "--out", str(output_path), str(input_path),
                ]
                try:
                    result = subprocess.run(
                        command, cwd=str(ROOT), capture_output=True,
                        text=True, timeout=TIMEOUT_SECONDS, check=False,
                    )
                except subprocess.TimeoutExpired:
                    return self.send_json(504, {"error": "obfuscation_timeout"})
                if result.returncode != 0 or not output_path.is_file():
                    return self.send_json(422, {"error": "obfuscation_failed"})
                output = output_path.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "application/octet-stream")
                self.send_header("Content-Disposition", 'attachment; filename="obfuscated.lua"')
                self.send_header("Content-Length", str(len(output)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(output)
        finally:
            JOBS.release()

    def do_OPTIONS(self):
        self.send_response(405)
        self.send_header("Allow", "GET, POST")
        self.end_headers()


if __name__ == "__main__":
    if not API_KEY:
        raise SystemExit("LIGHTSEC_API_KEY must be set in the hosting environment")
    port = int(os.environ.get("PORT", "10000"))
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    print("LightSec API listening on port %d" % port, flush=True)
    server.serve_forever()
