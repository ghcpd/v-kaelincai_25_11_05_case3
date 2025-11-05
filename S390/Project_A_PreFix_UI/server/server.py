#!/usr/bin/env python3
import http.server
import socketserver
import argparse
import os

parser = argparse.ArgumentParser()
parser.add_argument('--port', type=int, default=8001)
args = parser.parse_args()

cwd = os.path.dirname(__file__) + '/../src'
os.chdir(os.path.abspath(cwd))

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        # Reduce noise, but still print to stdout
        print(format % args)

with socketserver.TCPServer(("127.0.0.1", args.port), Handler) as httpd:
    print(f"Serving Project A Pre-Fix at http://127.0.0.1:{args.port}")
    httpd.serve_forever()
