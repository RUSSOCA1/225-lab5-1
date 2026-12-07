
from http.server import BaseHTTPRequestHandler, HTTPServer


def get_response(path):
    if path == "/health":
        return 200, "text/plain", "OK"

    if path == "/":
        return 200, "text/html", """
        <!DOCTYPE html>
        <html>
        <head>
            <title>CIT 225 Final DevOps Project</title>
            <style>
                body {
                    background: #e8eef5;
                    font-family: Arial, sans-serif;
                    text-align: center;
                    padding: 60px;
                }
                h1 { color: #b61e2e; }
                .content {
                    background: white;
                    padding: 30px;
                    border-radius: 12px;
                    max-width: 700px;
                    margin: auto;
                }
            </style>
        </head>
        <body>
            <div class="content">
                <h1>CIT 225 Final DevOps Project</h1>
                <h2>Christian Russo</h2>
                <p>Lab 5.1 - Demo and Retrospective</p>
                <p>CI/CD Pipeline Successfully Deployed!</p>
                <p>GitHub | Jenkins | Docker | Kubernetes</p>
            </div>
        </body>
        </html>
        """

    return 404, "text/plain", "Not Found"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, content_type, body = get_response(self.path)
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.end_headers()
        self.wfile.write(body.encode("utf-8"))


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8080), Handler)
    server.serve_forever()
