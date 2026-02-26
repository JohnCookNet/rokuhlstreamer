# MJPEG Project Changelog

## Initial Setup and Goals

* Started with the goal of streaming Linux Mint desktop to Roku TV using MJPEG.

* Chose MJPEG for its simplicity and broad compatibility.

## Early Development

* Developed a basic MJPEG streamer using Python and FFmpeg.

* Tested streaming to various clients including VLC and Roku.

## Challenges Encountered

* High bandwidth usage (\~14 Mb/s) causing network congestion.

* Frequent playback dropouts and stuttering on Roku.

* Limited image quality due to MJPEG compression artifacts.

## Network and Hardware Considerations

* Identified UniFi U6+ AP and Proxmox VM as key components in the network.

* Noted that MJPEG's high bandwidth negatively impacted Wi-Fi airtime fairness.

## Attempts to Optimize

* Tried reducing MJPEG quality settings to lower bandwidth.

* Explored alternative streaming protocols but stayed with MJPEG initially due to simplicity.

## Lessons Learned

* MJPEG is inefficient for desktop streaming, especially on congested Wi-Fi networks.

* Need for a more bandwidth-efficient codec to improve stability and quality.

## Transition Decision

* Decided to explore HLS streaming with H.264 codec for better performance and compatibility.

* Prepared groundwork for the HLS project based on learnings from MJPEG phase.
* 