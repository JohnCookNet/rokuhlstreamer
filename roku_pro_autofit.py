#!/usr/bin/env python3
import os
import subprocess
import threading
import time
import http.server
import socketserver
import socket
from pathlib import Path

PORT = 8080
STREAM_NAME = "stream.m3u8"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "hls_stream")

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('10.255.255.255', 1))
        IP = s.getsockname()[0]
    except Exception: IP = '127.0.0.1'
    finally: s.close()
    return IP

def get_screen_resolution():
    try:
        output = subprocess.check_output("xdpyinfo | grep dimensions", shell=True).decode()
        # Format is usually "dimensions:  1920x1080 pixels (508x285 millimeters)"
        res = output.split()[1]
        print(f"[INFO] Detected Native Resolution: {res}")
        return res
    except:
        print("[WARN] Could not detect resolution, defaulting to 1920x1080")
        return "1920x1080"

class ProGatewayHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        clean_path = self.path.split('?')[0]
        filename = os.path.basename(clean_path)
        if not filename or filename == "/": filename = STREAM_NAME
        filepath = os.path.join(OUTPUT_DIR, filename)
        if os.path.exists(filepath):
            self.send_response(200)
            self.send_header('Content-Type', 'application/vnd.apple.mpegurl' if filename.endswith(".m3u8") else 'video/MP2T')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            with open(filepath, 'rb') as f: self.wfile.write(f.read())
        else:
            self.send_error(404)

if __name__ == "__main__":
    if not os.path.exists(OUTPUT_DIR): os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.chdir(OUTPUT_DIR)

    native_res = get_screen_resolution()

    # THE AUTOFIT COMMAND
    # -s {native_res} tells FFmpeg how big the source is
    # -vf "scale=1280:720" ensures it fits the Roku screen perfectly
    cmd = [
        "ffmpeg", "-f", "x11grab", "-framerate", "30", "-s", native_res, "-i", ":0.0",
        "-f", "pulse", "-i", "default",
        "-map", "0:v:0", "-map", "1:a:0",
        "-vf", "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2", # Scale & Letterbox if needed
        "-c:v", "libx264", "-preset", "ultrafast", "-tune", "zerolatency",
        "-pix_fmt", "yuv420p", "-profile:v", "baseline", "-level", "3.0",
        "-x264-params", "keyint=60:min-keyint=60:scenecut=0",
        "-c:a", "aac", "-b:a", "128k", "-ac", "2", "-ar", "44100",
        "-f", "hls", "-hls_time", "2", "-hls_list_size", "6",
        "-hls_flags", "delete_segments+append_list+independent_segments+discont_start",
        STREAM_NAME
    ]

    ffmpeg_proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("[WAIT] Starting Auto-Fit Stream...")
    while not os.path.exists(STREAM_NAME) or os.path.getsize(STREAM_NAME) == 0: time.sleep(1)

    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.ThreadingTCPServer(("", PORT), ProGatewayHandler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()

    print(f"\n[READY] Auto-Fit Active! Native: {native_res} -> Stream: 1280x720")
    print(f"[ROKU URL] hls:http://{get_local_ip()}:{PORT}/{STREAM_NAME}")

    try:
        while True: time.sleep(1)
    except KeyboardInterrupt:
        ffmpeg_proc.terminate()
