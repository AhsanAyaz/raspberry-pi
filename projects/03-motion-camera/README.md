# 📸 Motion-Activated Camera

Capture photos or videos when motion is detected using a PIR sensor.

## Hardware

- Raspberry Pi Camera Module (or USB webcam)
- PIR Motion Sensor (HC-SR501)
- 3x jumper wires

## Wiring

```
PIR Sensor:
- VCC → Pin 2 (5V)
- OUT → Pin 11 (GPIO 17)
- GND → Pin 6 (GND)
```

## Features

- Motion detection with PIR sensor
- Photo/video capture on motion
- Adjustable sensitivity
- Email notifications with photos
- Web gallery of captures
- Night mode support
- Time-lapse mode

## Installation

```bash
# Enable camera
sudo raspi-config
# Navigate to Interface Options -> Camera -> Enable

cd projects/03-motion-camera
pip3 install -r requirements.txt
python3 src/motion_camera.py
```

## Usage

```bash
# Photo mode (default)
python3 src/motion_camera.py

# Video mode (10 second clips)
python3 src/motion_camera.py --video --duration 10

# With email alerts
python3 src/motion_camera.py --email your@email.com
```

## Configuration

- **Sensitivity**: Adjust potentiometer on PIR sensor
- **Detection Range**: Up to 7 meters
- **Delay**: Adjust PIR delay pot (5s-300s)

## Use Cases

- Home security
- Wildlife monitoring
- Package delivery detection
- Pet activity tracking
- Time-lapse with motion trigger
