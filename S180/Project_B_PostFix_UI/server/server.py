import http.server
import socketserver
import os

PORT = 8002
Handler = http.server.SimpleHTTPRequestHandler
os.chdir(os.path.join(os.path.dirname(__file__), '..', 'src'))

with socketserver.TCPServer(('', PORT), Handler) as httpd:
    print('Serving Project B at http://localhost:%s' % PORT)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('Shutting down')
        httpd.shutdown()
