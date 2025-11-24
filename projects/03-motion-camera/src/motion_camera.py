#!/usr/bin/env python3
"""Motion-activated camera with PIR sensor"""

import RPi.GPIO as GPIO
import time
from datetime import datetime
from pathlib import Path

try:
    from picamera import PiCamera
    CAMERA_AVAILABLE = True
except ImportError:
    CAMERA_AVAILABLE = False
    print("Warning: picamera not available")

PIR_PIN = 17
PHOTO_DIR = Path("captures")
PHOTO_DIR.mkdir(exist_ok=True)

def setup():
    """Setup GPIO"""
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(PIR_PIN, GPIO.IN)
    if CAMERA_AVAILABLE:
        camera = PiCamera()
        camera.resolution = (1920, 1080)
        return camera
    return None

def take_photo(camera):
    """Capture photo on motion"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = PHOTO_DIR / f"motion_{timestamp}.jpg"

    if camera:
        camera.capture(str(filename))
        print(f"📸 Captured: {filename}")
    else:
        print(f"📸 Would capture: {filename}")

    return filename

def main():
    """Main loop"""
    print("🎥 Motion Camera Starting...")
    camera = setup()

    try:
        print("Waiting for sensor to settle...")
        time.sleep(2)
        print("✅ Ready! Monitoring for motion...")

        while True:
            if GPIO.input(PIR_PIN):
                print("🚨 Motion detected!")
                take_photo(camera)
                time.sleep(5)  # Cooldown
            time.sleep(0.1)

    except KeyboardInterrupt:
        print("\n👋 Shutting down...")
    finally:
        GPIO.cleanup()
        if camera:
            camera.close()

if __name__ == "__main__":
    main()
