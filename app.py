from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import socket

class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        response = {
            "message": "Hello from my FIRST CI/CD PIPELINE!",
            "hostname": socket.gethostname(),
            "status": "healthy"
        }

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())

server = HTTPServer(("0.0.0.0", 5000), Handler)

print("Application running on port 5000")

server.serve_forever()
