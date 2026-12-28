import json, os, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

NAME = os.getenv("NAME", "app")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({"server": NAME, "time": time.time(), "padding": "x" * 500}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

ThreadingHTTPServer((os.getenv("HOST", "0.0.0.0"), 3000), Handler).serve_forever()
