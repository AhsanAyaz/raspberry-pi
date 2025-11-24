# 📹 Security Camera with Detection

Motion detection security camera with video recording and alerts.

## Hardware

- Raspberry Pi Camera Module or USB webcam
- Infrared LEDs for night vision (optional)
- PIR motion sensor (optional, for trigger)
- MicroSD card (32GB+ recommended)

## Features

- 24/7 recording or motion-triggered
- Motion detection (software or PIR sensor)
- Night vision support
- Email/push notifications with snapshots
- Web-based live view
- Cloud storage backup
- Multiple camera support
- Object detection (people, cars, animals)
- Facial recognition
- Time-stamped recordings
- Motion zones

## Installation

```bash
# Enable camera
sudo raspi-config
# Interface Options → Camera → Enable

pip3 install -r requirements.txt
python3 src/security_camera.py
```

## Configuration

```yaml
camera:
  resolution: [1280, 720]
  framerate: 30
  rotation: 0
  night_mode: true

recording:
  mode: "motion"  # continuous or motion
  video_length: 60  # seconds per file
  retention_days: 7

motion_detection:
  sensitivity: 15  # 1-100
  min_area: 500  # pixels
  zones:
    - [100, 100, 500, 400]  # [x, y, width, height]

notifications:
  enabled: true
  email: "you@email.com"
  cooldown: 300  # seconds between alerts

storage:
  local_path: "/media/recordings"
  cloud_backup: false
  cloud_provider: "dropbox"
```

## Motion Detection

### Software Motion Detection
- Uses OpenCV
- Configurable sensitivity
- Define detection zones
- Filter by object size
- No extra hardware needed

### PIR Sensor Motion Detection
- Hardware trigger
- More reliable
- Lower false positives
- Requires sensor ($3)

## Recording Modes

### Continuous Recording
- Record 24/7
- Split into manageable chunks
- Higher storage needs
- Professional monitoring

### Motion-Triggered
- Records only when motion detected
- Saves storage
- May miss events
- Good for home use

### Scheduled Recording
- Record during specific hours
- Combine with motion detection
- Smart storage management

## Web Interface

Live view at `http://raspberrypi.local:5000`

Features:
- Live camera feed
- Playback recordings
- Download videos
- Configure settings
- View event log
- Snapshot capture

## Object Detection (Advanced)

Using TensorFlow Lite:
- Detect people
- Detect vehicles
- Detect animals
- Custom object training
- Alert on specific objects

```python
# Enable object detection
object_detection:
  enabled: true
  model: "ssd_mobilenet"
  classes: ["person", "car", "dog"]
  confidence_threshold: 0.6
```

## Storage Management

Automatic cleanup:
```yaml
storage:
  max_size_gb: 50
  retention_days: 7
  priority: "motion"  # Keep motion videos longer
```

## Multiple Cameras

```yaml
cameras:
  - name: "Front Door"
    id: 0
    location: "entrance"

  - name: "Backyard"
    id: 1
    location: "garden"
```

## Night Vision

### Infrared LEDs
- Add IR LED array
- Camera must support IR (remove IR filter)
- Automatic day/night switching

### NoIR Camera
- Raspberry Pi NoIR camera
- Sensitive to infrared
- Needs IR illumination
- Black & white at night

## Privacy Considerations

- Post signs about recording
- Check local laws
- Secure storage
- Password protect access
- Don't record private areas
- Respect neighbors' privacy

## Cloud Backup

Supported services:
- Dropbox
- Google Drive
- Amazon S3
- FTP server
- NAS

Auto-upload:
- Motion events only
- Scheduled backup
- Incremental sync

## Power Backup

Recommended:
- UPS for continuous power
- Battery backup
- Prevents data corruption
- Maintains recording during outages

## Use Cases

- Home security
- Baby monitor
- Pet monitor
- Package delivery detection
- Wildlife observation
- Time-lapse security
- Business surveillance
- Parking monitoring

## Legal Notes

- Check surveillance laws
- Notification requirements
- Data retention limits
- Audio recording restrictions
- Public vs private property

## Performance Tips

- Use H264 hardware encoding
- Lower resolution for less storage
- Adjust framerate (15-30fps)
- Use motion detection to save power
- Overscan SD card
