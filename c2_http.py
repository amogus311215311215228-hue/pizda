from http.server import BaseHTTPRequestHandler, HTTPServer
import os

class H(BaseHTTPRequestHandler):
    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(n)
        out = f"upload_{self.client_address[0]}.json"
        with open(out, "wb") as f:
            f.write(body)
        print(f"[+] {self.client_address[0]} -> {out} ({len(body)} bytes)")
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")

    def log_message(self, *a): pass

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 4444), H).serve_forever()