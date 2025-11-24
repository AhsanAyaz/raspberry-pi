# ⏱️ Time-Lapse Camera

Automated time-lapse photography - capture stunning videos of slow processes.

## Hardware

- Raspberry Pi Camera Module or USB webcam

## Features

- Customizable intervals
- Auto-exposure adjustment
- Timestamp overlay
- Video compilation
- Scheduled captures
- Motion-triggered mode
- Cloud backup
- Preview mode

## Installation

```bash
# Enable camera
sudo raspi-config
# Interface Options → Camera → Enable

pip3 install -r requirements.txt
python3 src/timelapse.py
```

## Usage

```bash
# Capture every 30 seconds for 1 hour
python3 src/timelapse.py --interval 30 --duration 3600

# Sunrise timelapse (5am-8am, 1 photo/min)
python3 src/timelapse.py --interval 60 --start 05:00 --end 08:00

# Compile existing photos to video
python3 src/timelapse.py --compile photos/ --fps 30
```

## Configuration

```yaml
camera:
  resolution: [1920, 1080]
  rotation: 0
  iso: 0  # Auto

capture:
  interval: 60  # seconds
  total_shots: 1000
  format: "jpg"

video:
  fps: 30
  codec: "h264"
  quality: 23
```

## Time-Lapse Ideas

### Nature
- Sunset/sunrise (1 photo/10s)
- Plant growth (1 photo/hour, days/weeks)
- Clouds moving (1 photo/5s)
- Seasonal changes (1 photo/day for year)

### Projects
- 3D printing (1 photo/layer)
- Art creation (1 photo/5min)
- Construction (1 photo/hour)
- Cooking (1 photo/30s)

### Science
- Crystal formation (1 photo/hour)
- Ice melting (1 photo/min)
- Fermentation (1 photo/hour)
- Chemical reactions (1 photo/sec)

## Tips

- **Stability**: Use tripod or mount
- **Power**: Keep Pi plugged in
- **Lighting**: Consistent light important
- **Storage**: Use high-capacity SD card
- **Battery**: UPS for uninterrupted capture
- **Interval**: Faster = more storage needed

## Storage Calculation

1920x1080 JPEG ≈ 500KB/photo

- 1 photo/min for 1 hour = 60 photos = 30MB
- 1 photo/min for 24 hours = 1440 photos = 720MB
- 1 photo/hour for 30 days = 720 photos = 360MB

## Compilation

```bash
# Create MP4 at 30fps
ffmpeg -framerate 30 -pattern_type glob -i 'photos/*.jpg' \
  -c:v libx264 -pix_fmt yuv420p timelapse.mp4
```
