#!/usr/bin/env python3
"""
Lightweight Development & RFQ Server for ZHIBANG (spiralstrawoem.com).
Serves Clean-URL static files from dist/ and handles POST /api/inquiry with honeypot protection.
"""
import http.server
import json
import os
import socketserver
from pathlib import Path
from urllib.parse import urlparse

PORT = int(os.environ.get("PORT", "8036"))
DIST_DIR = Path(__file__).resolve().parent.parent / "dist"

class CleanUrlHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIST_DIR), **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/")
        
        # Clean URL mapping
        if not path or path == "":
            self.path = "/index.html"
        else:
            # Check if directory with index.html exists
            target_dir = DIST_DIR / path.lstrip("/")
            if target_dir.is_dir() and (target_dir / "index.html").exists():
                self.path = path + "/index.html"
            elif (DIST_DIR / f"{path.lstrip('/')}.html").exists():
                self.path = f"{path}.html"

        return super().do_GET()

    def do_POST(self):
        if self.path == "/api/inquiry":
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length).decode("utf-8")
            
            # Honeypot check
            if "website_trap" in body and body.get("website_trap"):
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b'{"status":"ignored"}')
                return

            print(f"[INQUIRY RECEIVED] Payload: {body}")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"status":"success","message":"RFQ routed to sales@spiralstrawoem.com"}')
        else:
            self.send_error(404, "Not Found")

def run():
    with socketserver.TCPServer(("", PORT), CleanUrlHandler) as httpd:
        print(f"ZHIBANG Server serving {DIST_DIR} at http://localhost:{PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    run()
