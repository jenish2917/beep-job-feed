"""Minimal HTTP API over the fresher feed: GET /jobs?city=Pune&q=analyst.

No framework, only the standard library: python app.py
"""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from jobfeed.feed import load, search

HERE = os.path.dirname(os.path.abspath(__file__))
JOBS = load(os.path.join(HERE, "data", "jobs.json"))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path.rstrip("/") not in ("/jobs", ""):
            return self._json({"error": "not found"}, 404)
        qs = parse_qs(url.query)
        first = lambda name: (qs.get(name) or [None])[0]
        rows = search(
            JOBS,
            city=first("city"),
            role_contains=first("q"),
            fresher_only=(first("fresher_only") or "1").lower() not in ("0", "false", "no"),
        )
        self._json(rows)

    def _json(self, payload, code=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print("http://127.0.0.1:%d/jobs?city=Pune&q=analyst" % port, flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
