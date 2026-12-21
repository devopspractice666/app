#!/usr/bin/env python3

from http.server import BaseHTTPRequestHandler, HTTPServer
import os

HOST = "0.0.0.0"
PORT = 8080
SECRET = os.environ.get("SECRET", "no-secret-configured")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        page = f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="utf-8" />
  <title>webapp</title>
</head>
<body>
  <h1>Web application</h1>
  <p>Nginx sidecar проксирует запросы сюда.</p>
  <p>Secret from Secret Manager new version second time: <b>{SECRET}</b></p>
</body>
</html>
"""
        body = page.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args), flush=True)


if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), Handler)
    print(f"app listening on http://{HOST}:{PORT}", flush=True)
    server.serve_forever()
