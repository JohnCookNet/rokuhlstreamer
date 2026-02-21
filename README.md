# Roku Pro HLS Gateway Streamer

This Python script captures your Linux Mint desktop screen and audio, encodes it into an H.264 HLS stream optimized for Roku IP Camera apps, and serves it over HTTP.

---

## Features

- Automatically detects your desktop resolution and scales it to 1280x720 for Roku compatibility.
- Uses FFmpeg with professional-grade muxer flags to ensure Roku hardware decoder compatibility.
- Handles URL query parameters gracefully for Roku's stream requests.
- Serves the HLS stream via a lightweight Python HTTP server.
- Supports audio capture and encoding with AAC.

---

## Requirements

- Linux Mint or compatible Linux distribution with X11.
- Python 3.x
- FFmpeg installed and accessible in your PATH.
- `xdpyinfo` installed (usually part of `x11-utils` package).

---

## Usage

1. Clone or download this repository.
2. Run the script:

   ```bash
   python3 roku_pro_autofit.py
   ```

3. The script will detect your desktop resolution, start capturing and encoding, and serve the HLS stream.
4. The terminal will display the URL to use in your Roku IP Camera app, e.g.:

   ```
   hls:http://192.168.101.113:8080/stream.m3u8
   ```

5. In the Roku IP Camera app, add a new camera with the above URL as the Stream URL.

---

## Notes

- The stream URL must start with `hls:` to indicate to the Roku app that this is an HLS stream.
- The script uses a fixed GOP of 2 seconds (60 frames at 30fps) to ensure smooth playback.
- The script uses baseline profile H.264 for maximum compatibility.
- The HTTP server handles query parameters in URLs to avoid 404 errors.

---

## Troubleshooting

- If the stream does not play, verify FFmpeg is installed and working.
- Check your firewall settings to ensure port 8080 is open.
- Use VLC to test the stream URL directly.

---

## License

MIT License

---

## Author

Your Name
