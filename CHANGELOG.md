# HLS Project Changelog

## Initial Setup and Challenges
- Started with Miracast streaming from Linux Mint VM to Hisense Roku TV.
- Encountered frequent dropouts and compatibility issues due to Wi-Fi Direct and VM networking limitations.

## Early Streaming Attempts
- Tried basic FFmpeg HLS streaming with default settings.
- Playback failed on Celluloid and Roku IP Camera app with "Playback terminated abnormally" errors.
- VLC could play the stream, indicating encoding was mostly correct.

## Diagnosis and Fixes
- Identified need for constant frame rate (CFR) and fixed GOP to satisfy Roku hardware decoder.
- Added `-r 30` and `-vsync cfr` flags to FFmpeg command.
- Disabled audio initially to isolate video issues.

## Roku IP Camera App Specifics
- Learned Roku IP Camera app requires `hls:` prefix in stream URL.
- Discovered Roku app adds query parameters (`?`) to URLs, causing 404 errors.
- Created a custom Python HTTP server to strip query parameters and serve files correctly.

## ONVIF Compatibility and Bitstream Format
- Added Annex B bitstream filter (`-bsf:v h264_mp4toannexb`) to emulate ONVIF camera streams.
- Fixed GOP interval and profile to baseline 3.0 for maximum compatibility.

## Auto-Resolution and Scaling
- Implemented automatic desktop resolution detection using `xdpyinfo`.
- Added scaling and padding filters to fit 720p Roku screen without cropping.

## Bandwidth and Quality Improvements
- Transitioned from MJPEG (~14 Mb/s) to H.264 (~200 kb/s), achieving ~70x bandwidth reduction.
- Improved image quality and reduced network airtime usage.

## Final Outcome
- Stable, low-latency HLS stream compatible with Roku IP Camera app.
- Stream URL format: `hls:http://<vm_ip>:8080/stream.m3u8`.
- Documented usage and troubleshooting in README.md.
