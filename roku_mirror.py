#!/usr/bin/env python3
import http.server
import socketserver
import subprocess
import time

class CamHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        print(f"Roku Connected: {self.client_address}")
        if '/stream.mjpg' in self.path:
            self.send_response(200)
            self.send_header('Content-type', 'multipart/x-mixed-replace; boundary=frame')
            self.end_headers()

            cmd = [
                'ffmpeg', '-f', 'x11grab', '-s', '1920x1080', '-i', ':0.0',
                '-r', '10',
                '-vf', 'scale=1280:720:flags=lanczos,unsharp=5:5:1.0',
                '-pix_fmt', 'yuvj420p',
                '-vcodec', 'mjpeg', '-q:v', '6',
                '-f', 'mjpeg', '-'
            ]
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10**7)

            try:
                data = b""
                while True:
                    chunk = proc.stdout.read(8192)
                    if not chunk:
                        break
                    data += chunk

                    while True:
                        start = data.find(b'\xff\xd8')
                        end = data.find(b'\xff\xd9')
                        if start != -1 and end != -1 and end > start:
                            jpg = data[start:end+2]
                            data = data[end+2:]

                            # Send HTTP frame
                            self.wfile.write(b"--frame\r\n")
                            self.wfile.write(b"Content-Type: image/jpeg\r\n")
                            self.wfile.write(b"Content-Length: " + str(len(jpg)).encode() + b"\r\n\r\n")
                            self.wfile.write(jpg)
                            self.wfile.write(b"\r\n")
                            self.wfile.flush()
                        else:
                            break
            except (BrokenPipeError, ConnectionResetError):
                print("Roku disconnected.")
            finally:
                proc.terminate()
        else:
            self.send_response(404)
            self.end_headers()

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("", 8080), CamHandler) as httpd:
    print("Roku Mirror Server running on port 8080")
    httpd.serve_forever()
