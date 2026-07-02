import http.server
import socketserver
import os
import sys

PORT = 8765
DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(DIR)

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        print(f"[{self.address_string()}] {format % args}")

class ThreadedServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True

with ThreadedServer(("0.0.0.0", PORT), Handler) as httpd:
    print(f"Wynntils map tiles server running at http://localhost:{PORT}")
    print(f"Serving {len([f for f in os.listdir(DIR) if f.endswith('.png')])} tiles")
    print("Press Ctrl+C to stop")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")
