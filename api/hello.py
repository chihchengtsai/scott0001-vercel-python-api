from http.server import BaseHTTPRequestHandler
import json

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()

        data = {"message": "Hello from Python API on Vercel!"}
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))
