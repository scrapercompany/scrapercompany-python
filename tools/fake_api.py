#!/usr/bin/env python3
"""A tiny fake of the ScraperCompany API that replays the spec-derived fixtures over real HTTP.

For smoke-testing the *built* packages (tools/smoke/run.sh). It is not a mock of the API's behaviour:
it only maps ``METHOD /path`` to the response example in ``fixtures/``, checks the ``x-api-key`` header
and adds the credit headers. ``GET /v1/_smoke/flaky`` answers 429 once, then 200, to exercise retries.

    python tools/fake_api.py            # prints the port on stdout and serves until killed
"""

from __future__ import annotations

import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

FIXTURES = Path(__file__).resolve().parent.parent / "fixtures"
API_KEY = "sk_smoke"
MANIFEST = json.loads((FIXTURES / "manifest.json").read_text())["operations"]
ROUTES = {(o["http_method"], o["path"]): o for o in MANIFEST}
_flaky_seen: set[str] = set()
_hits: dict[str, int] = {}
_lock = threading.Lock()


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args: object) -> None:  # keep test output quiet
        pass

    def _send(self, status: int, body: object, extra: dict[str, str] | None = None) -> None:
        payload = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(payload)))
        self.send_header("x-request-id", "req_smoke")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(payload)

    def _handle(self) -> None:
        length = int(self.headers.get("content-length") or 0)
        if length:
            self.rfile.read(length)
        path, _, query = self.path.partition("?")
        if self.headers.get("x-api-key") != API_KEY:
            return self._send(401, {"detail": "missing or invalid API key"})
        if path == "/v1/_smoke/flaky":
            with _lock:
                first = query not in _flaky_seen
                _flaky_seen.add(query)
            if first:
                return self._send(429, {"detail": "rate limit 60/min exceeded"})
            return self._send(200, {"ok": True})
        if path == "/v1/_smoke/truncated":
            # Headers (and a charge, in the real API) go out, then the body is cut short.
            with _lock:
                _hits[query] = _hits.get(query, 0) + 1
            self.send_response(200)
            self.send_header("content-type", "application/json")
            self.send_header("content-length", "1000")
            self.send_header("x-credits-charged", "5")
            self.end_headers()
            self.wfile.write(b'{"partial"')
            self.wfile.flush()
            self.close_connection = True
            return
        if path == "/v1/_smoke/hits":
            return self._send(200, {"hits": _hits.get(query, 0)})
        if path == "/v1/_smoke/redirect":
            self.send_response(308)
            self.send_header("location", "http://127.0.0.1:1/elsewhere")
            self.send_header("content-length", "0")
            self.end_headers()
            return
        op = ROUTES.get((self.command, path))
        if op is None:
            return self._send(404, {"detail": "not found"})
        body = json.loads((FIXTURES / op["response_fixture"]).read_text())
        self._send(op["status"], body, {"x-credits-charged": str(op["credits"]), "x-credits-remaining": "4242"})

    do_GET = do_POST = _handle


def main() -> None:
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    print(server.server_address[1], flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    sys.exit(main())
