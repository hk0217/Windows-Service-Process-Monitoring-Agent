from http.server import BaseHTTPRequestHandler, HTTPServer
import time

class Server(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/logs":

            try:
                time.sleep(0.1)  # wait if file writing is happening

                with open("report.txt","r",encoding="utf-8") as f:
                    data = f.read()

            except:
                data = "No logs yet..."

            self.send_response(200)
            self.send_header("Content-type","text/plain")
            self.send_header("Cache-Control","no-cache")
            self.end_headers()

            self.wfile.write(data.encode())

        else:

            with open("dashboard.html","r",encoding="utf-8") as f:
                html = f.read()

            self.send_response(200)
            self.send_header("Content-type","text/html")
            self.end_headers()

            self.wfile.write(html.encode())


server = HTTPServer(("localhost",5000),Server)

print("Dashboard running → http://localhost:5000")

server.serve_forever()