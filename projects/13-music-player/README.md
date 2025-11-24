# 🎵 Networked Music Player

Multi-room audio streaming system using your Raspberry Pi.

## Features

- Stream music to multiple Pis
- Web-based player interface
- Playlist management
- Volume control
- Sync playback across rooms
- Airplay/DLNA support
- Spotify Connect
- Internet radio
- Local music library

## Hardware

- USB sound card or DAC (optional, for better audio)
- Speakers (3.5mm or USB)
- For HiFi: HiFiBerry DAC

## Technologies

### Option 1: MPD (Music Player Daemon)
- Lightweight
- Network streaming
- Web clients available
- CLI control

### Option 2: Mopidy
- Modern
- Spotify integration
- Web interface
- Extensible

### Option 3: Volumio
- Ready-made solution
- Beautiful UI
- Multi-room
- Many streaming services

## Installation (Mopidy)

```bash
# Install Mopidy
sudo apt-get install mopidy mopidy-mpd

# Install extensions
pip3 install Mopidy-Iris  # Web interface

# Configure
sudo nano /etc/mopidy/mopidy.conf
```

## Configuration

```ini
[audio]
output = autoaudiosink

[mpd]
enabled = true
hostname = 0.0.0.0
port = 6600

[http]
enabled = true
hostname = 0.0.0.0
port = 6680

[file]
enabled = true
media_dirs = /home/pi/Music

[spotify]
enabled = true
username = YOUR_USERNAME
password = YOUR_PASSWORD
client_id = YOUR_CLIENT_ID
client_secret = YOUR_CLIENT_SECRET
```

## Web Interface

Access Iris interface at:
`http://raspberrypi.local:6680/iris`

Features:
- Browse library
- Search music
- Create playlists
- Queue management
- Now playing
- Remote control

## Multi-Room Audio

Sync multiple Raspberry Pis:

### Using Snapcast
- Server on one Pi
- Clients on all Pis
- Perfect sync
- Low latency

### Setup
```bash
# Server Pi
sudo apt-get install snapserver

# Client Pis
sudo apt-get install snapclient
```

## Music Sources

- Local files (MP3, FLAC, OGG)
- Spotify (with Premium)
- Internet radio
- Podcast feeds
- YouTube Music (with extension)
- Soundcloud
- Bandcamp

## Hardware Upgrades

### Better Audio Quality
- **HiFiBerry DAC+**: $35, excellent quality
- **USB DAC**: Various options
- **I2S DAC**: Best quality

### Amplifier
- **HiFiBerry Amp2**: Built-in amp
- **External amp**: For larger speakers

## Mobile Control

- Mopidy apps for iOS/Android
- MPD clients (many available)
- Web interface (works on mobile)
- Home Assistant integration

## Automation

- Wake up to music
- Music based on time of day
- Voice control integration
- Motion-activated playback

## Use Cases

- Whole-home audio
- Bedroom alarm clock
- Kitchen radio
- Garage speakers
- Garden party
- Office background music
