# Roku MJPEG Desktop Streamer

Stream your Linux Mint VM desktop to a Roku TV using a custom low-latency MJPEG HTTP server.  
Bypasses unstable Miracast and Wi-Fi Direct issues by using a simple, robust HTTP MJPEG stream compatible with Roku's IP Camera apps.

---

## Features

- **Real-time Streaming**: Desktop streaming at 720p and ~10 FPS.
- **Low Latency**: Optimized for dashboards and terminal monitoring.
- **Network Friendly**: Works over standard LAN/Wi-Fi without Miracast or P2P.
- **Lightweight**: Python server using `ffmpeg` and standard libraries.
- **Compatibility**: Works with Hisense Roku TVs and standalone Roku devices.

---

## Requirements

- **OS**: Linux Mint (or any Linux with X11).
- **Python**: Python 3.x.
- **FFmpeg**: Installed and accessible in your PATH.
- **Roku App**: An IP Camera viewer app (e.g., "IP Camera Viewer").
- **Network**: Linux VM and Roku TV must be on the same subnet.

---

## Installation

1. Clone or download this repository to your Linux Mint VM.

2. Ensure `ffmpeg` and `python3` are installed:
   ```bash
   sudo apt update
   sudo apt install ffmpeg python3
   ```

3. Make the Python script executable:
   ```bash
   chmod +x roku_mirror.py
   ```

---

## Usage

1. Run the Python MJPEG server on your VM:
   ```bash
   python3 roku_mirror.py
   ```

2. On your Roku TV, open your chosen IP Camera app.

3. Add a new camera using the following URL format:
   ```text
   http://[YOUR_VM_IP_ADDRESS]:8080/stream.mjpg
   ```

4. Connect to start the stream.

---

## Configuration

The core streaming logic uses `ffmpeg` with specific filters for clarity:

```python
cmd = [
    'ffmpeg', '-f', 'x11grab', '-s', '1920x1080', '-i', ':0.0',
    '-r', '10',
    '-vf', 'scale=1280:720:flags=lanczos,unsharp=5:5:1.0',
    '-pix_fmt', 'yuvj420p',
    '-vcodec', 'mjpeg',
    '-q:v', '6',
    '-f', 'mjpeg',
    '-'
]
```

- **`-r 10`**: Sets the frame rate to 10 FPS to prevent buffer backup.
- **`scale=1280:720`**: Downscales to 720p to reduce TV processing load.
- **`unsharp=5:5:1.0`**: Sharpens text edges for better readability.
- **`-q:v 6`**: High-quality JPEG setting for clear dashboard visuals.

---

## Troubleshooting

- **10-Second Lag**: Usually caused by the Roku buffer backing up. Ensure you are using the `wfile.flush()` command in the Python script and that the frame rate is not set too high for the TV's processor.
- **Fuzzy Text**: Try switching your Linux Mint theme to **Dark Mode**. JPEG handles white text on black backgrounds much better than the reverse.
- **Immediate Disconnect**: The Roku app may have a timeout. Ensure the Python script is running and `ffmpeg` is successfully capturing the screen.

---

## Tips

- **Desktop Launcher**: Create a `.desktop` file or a Mint launcher to start the stream with one click.
- **Font Size**: Increasing your system font size by 2pt can significantly improve readability over the stream.
- **Terminal Logs**: Keep the terminal open while running to monitor when the Roku connects or disconnects.

---

## License

MIT License — Feel free to use, modify, and share!

---

## Contributing

Contributions and improvements are welcome! Please open an issue or a pull request on GitHub.

---

Enjoy your smooth, low-latency Linux desktop streaming to Roku TV!
