#!/usr/bin/env python3
"""RGB LED Mood Light Controller"""

import RPi.GPIO as GPIO
import time
import math
from flask import Flask, render_template_string, request, jsonify

# GPIO pins
RED_PIN = 17
GREEN_PIN = 27
BLUE_PIN = 22

class MoodLight:
    def __init__(self):
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(RED_PIN, GPIO.OUT)
        GPIO.setup(GREEN_PIN, GPIO.OUT)
        GPIO.setup(BLUE_PIN, GPIO.OUT)

        self.red_pwm = GPIO.PWM(RED_PIN, 100)
        self.green_pwm = GPIO.PWM(GREEN_PIN, 100)
        self.blue_pwm = GPIO.PWM(BLUE_PIN, 100)

        self.red_pwm.start(0)
        self.green_pwm.start(0)
        self.blue_pwm.start(0)

    def set_color(self, r, g, b):
        """Set RGB color (0-255)"""
        self.red_pwm.ChangeDutyCycle(r / 255 * 100)
        self.green_pwm.ChangeDutyCycle(g / 255 * 100)
        self.blue_pwm.ChangeDutyCycle(b / 255 * 100)

    def set_hex(self, hex_color):
        """Set color from hex string"""
        hex_color = hex_color.lstrip('#')
        r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        self.set_color(r, g, b)

    def cleanup(self):
        self.red_pwm.stop()
        self.green_pwm.stop()
        self.blue_pwm.stop()
        GPIO.cleanup()

# Flask app
app = Flask(__name__)
light = MoodLight()

HTML = """
<!DOCTYPE html>
<html>
<head><title>Mood Light</title>
<style>
body { font-family: Arial; text-align: center; background: #222; color: white; }
#preview { width: 300px; height: 300px; border-radius: 50%; margin: 50px auto; }
input[type='color'] { width: 200px; height: 100px; }
</style>
</head>
<body>
<h1>💡 Mood Light Controller</h1>
<div id="preview"></div>
<input type="color" id="colorPicker" value="#FF0000">
<script>
document.getElementById('colorPicker').addEventListener('input', (e) => {
    const color = e.target.value;
    document.getElementById('preview').style.background = color;
    fetch('/color', {method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({color: color})});
});
</script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/color', methods=['POST'])
def set_color():
    color = request.json.get('color', '#000000')
    light.set_hex(color)
    return jsonify({'status': 'ok'})

if __name__ == "__main__":
    try:
        app.run(host='0.0.0.0', port=5000)
    finally:
        light.cleanup()
