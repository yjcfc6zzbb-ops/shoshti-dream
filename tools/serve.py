"""Tiny local server helper for the Shoushti Dream static site.

Run: python tools/serve.py
Then open http://127.0.0.1:8000
"""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
server = ThreadingHTTPServer(("0.0.0.0", 8000), SimpleHTTPRequestHandler)
print("Shoushti Dream: http://127.0.0.1:8000")
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
finally:
    server.server_close()
