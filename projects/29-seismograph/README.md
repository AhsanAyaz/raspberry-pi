# 🌍 DIY Seismograph

Build an earthquake detection system using accelerometer sensor.

## Overview

Detect and record ground vibrations, tremors, and earthquakes with a DIY seismograph!

## Hardware

- **MPU-6050** or **ADXL345** accelerometer (~$3-5)
- Optional: Raspberry Pi Sense HAT (has accelerometer built-in)
- Stable mounting surface
- Rubber feet for vibration isolation

## Wiring (MPU-6050)

```
MPU-6050 → Raspberry Pi (I2C)
VCC → 3.3V (Pin 1)
GND → GND (Pin 6)
SCL → GPIO 3 (Pin 5, SCL)
SDA → GPIO 2 (Pin 3, SDA)
```

Enable I2C:
```bash
sudo raspi-config
# Interface Options → I2C → Enable
```

## Installation

```bash
# Install I2C tools
sudo apt install i2c-tools python3-smbus

# Verify sensor
i2cdetect -y 1
# Should see address 0x68 (MPU-6050) or 0x53 (ADXL345)

# Install Python libraries
pip3 install -r requirements.txt
```

## Implementation

See `src/seismograph.py` for full implementation with:
- Real-time accelerometer reading
- Magnitude calculation
- Earthquake detection
- Web dashboard with live graphs
- Event logging
- Email/push notifications

## Configuration

```yaml
sensor:
  type: "MPU6050"  # or ADXL345
  address: 0x68
  sample_rate: 100  # Hz

detection:
  threshold: 0.1  # g-force threshold
  duration: 1.0   # seconds to confirm quake
  cooldown: 60    # seconds between alerts

magnitude:
  # Simplified magnitude calculation
  # Real seismographs use complex algorithms
  formula: "log10"

alerts:
  email: "you@email.com"
  threshold: 2.0  # Magnitude to trigger alert

logging:
  file: "data/earthquake_log.csv"
  continuous: true
  retention_days: 365
```

## How It Works

1. **Read Accelerometer**: Get X, Y, Z acceleration
2. **Calculate Magnitude**: √(X² + Y² + Z²)
3. **Filter Noise**: Remove small vibrations
4. **Detect Events**: Sustained high readings = earthquake
5. **Log Data**: Record all events
6. **Alert**: Notify on significant events

## Calibration

```python
# Calibrate sensor
python3 src/calibrate.py

# This will:
# 1. Read baseline (no movement)
# 2. Calculate noise floor
# 3. Set appropriate thresholds
# 4. Save calibration
```

## Usage

```bash
# Start seismograph
python3 src/seismograph.py

# With web dashboard
python3 src/seismograph.py --web

# Verbose logging
python3 src/seismograph.py --verbose

# Test mode (lower threshold)
python3 src/seismograph.py --test
```

## Web Dashboard

Access at `http://raspberrypi.local:5000`

Features:
- Live accelerometer graph
- Recent events list
- Earthquake magnitude
- Event history
- Map of events (if GPS added)
- Export data

## Earthquake Magnitude Scale

```
Micro:      < 2.0  - Not felt, recorded by seismographs
Minor:      2.0-3.9 - Felt, rarely causes damage
Light:      4.0-4.9 - Noticeable shaking, minor damage
Moderate:   5.0-5.9 - Damage to weak structures
Strong:     6.0-6.9 - Destructive
Major:      7.0-7.9 - Serious damage
Great:      8.0+    - Catastrophic damage
```

Note: DIY seismograph gives **relative** readings, not precise Richter scale.

## Sensitivity

### Detectable Events

**Will detect:**
- Earthquakes (magnitude 3+ if within 100km)
- Large trucks passing
- Construction nearby
- Footsteps in room
- Door slams

**May not detect:**
- Distant earthquakes (< magnitude 5)
- Very slow motion
- High-frequency vibrations

### Improve Sensitivity

1. **Stable mounting**: Heavy, solid surface
2. **Vibration isolation**: Rubber feet
3. **Away from noise**: No walking nearby
4. **Ground floor**: Better coupling to earth
5. **Solid foundation**: Concrete slab ideal

## Data Logging

Continuous logging:
```csv
timestamp,x_accel,y_accel,z_accel,magnitude,event_type
2024-01-15T14:23:45,0.02,0.01,1.01,0.05,normal
2024-01-15T14:25:12,0.15,0.12,1.15,0.35,vibration
2024-01-15T14:30:00,0.45,0.52,1.34,1.12,earthquake
```

## Event Classification

```python
magnitude = calculate_magnitude(x, y, z)

if magnitude < 0.05:
    event = "noise"
elif magnitude < 0.2:
    event = "minor_vibration"
elif magnitude < 0.5:
    event = "moderate_vibration"
elif magnitude < 1.0:
    event = "strong_vibration"
else:
    event = "earthquake"
```

## Integration

### Home Assistant

```yaml
sensor:
  - platform: mqtt
    name: "Seismograph Magnitude"
    state_topic: "seismograph/magnitude"
    unit_of_measurement: "magnitude"

binary_sensor:
  - platform: mqtt
    name: "Earthquake Alert"
    state_topic: "seismograph/alert"
```

### IFTTT

Trigger on earthquake:
- Send notification
- Turn on lights
- Sound alarm
- Post to social media

### Twitter Bot

Auto-tweet earthquakes:
```python
import tweepy

def tweet_earthquake(magnitude, time):
    message = f"Earthquake detected! Magnitude: {magnitude} at {time}"
    api.update_status(message)
```

## Network of Sensors

Multiple Raspberry Pi seismographs:
- Different locations
- Compare readings
- Triangulate epicenter
- Improve accuracy

```python
# Central server
from flask import Flask, request

@app.route('/report', methods=['POST'])
def report_reading():
    data = request.json
    # Store reading with location
    analyze_multiple_sensors(data)
```

## Scientific Value

### Citizen Science

- Contribute to earthquake research
- Join networks like Raspberry Shake
- Submit data to USGS
- Educational purposes

### Data Sharing

- Upload to cloud
- Share with researchers
- Contribute to seismic maps
- Help improve early warning

## Educational Use

Great for teaching:
- Physics (waves, acceleration)
- Geology (earthquakes, seismology)
- Data science (analysis, visualization)
- Programming (real-time systems)

## Advanced Features

### Frequency Analysis

```python
from scipy import signal

# FFT to analyze frequencies
freqs, psd = signal.periodogram(accelerometer_data, sample_rate)

# P-waves vs S-waves
# P-waves: 5-15 Hz
# S-waves: 1-5 Hz
```

### Machine Learning

Train model to classify:
- Earthquakes
- Explosions
- Traffic
- Construction
- Walking
- Background noise

### GPS Integration

Add GPS module:
- Precise timing (for triangulation)
- Location data
- Sync multiple sensors

### Early Warning

- Detect P-waves (first, faster waves)
- Alert before S-waves (slower, destructive)
- Seconds of warning = valuable!

## Historical Data

Store long-term:
- SQLite database
- Monthly summaries
- Visualizations
- Export for analysis

```python
import sqlite3

# Store event
def log_earthquake(timestamp, magnitude, duration):
    conn = sqlite3.connect('earthquakes.db')
    c = conn.cursor()
    c.execute('INSERT INTO events VALUES (?, ?, ?)',
              (timestamp, magnitude, duration))
    conn.commit()
```

## Troubleshooting

**Constant high readings**
- Sensor not calibrated
- Too sensitive threshold
- Mounting not stable
- Electrical noise

**No readings detected**
- Check wiring
- Verify I2C address
- Test sensor with i2cdetect
- Check power supply

**False alarms**
- Increase threshold
- Add noise filtering
- Improve mounting
- Longer confirmation time

**Missed real events**
- Decrease threshold
- Check sensor placement
- Verify sample rate
- Improve sensitivity

## Cost

- MPU-6050: $3-5
- Wires: $1
- Mounting: $5-10
- **Total: ~$10-15**

Professional seismographs: $1000-10,000+

## Limitations

### DIY Limitations

- Not as sensitive as professional
- Limited frequency range
- Temperature drift
- Need calibration
- False positives from local vibrations

### Not Suitable For

- Official earthquake reporting
- Early warning systems
- Structural monitoring
- Critical applications

### Good For

- Education
- Hobby project
- Local monitoring
- Citizen science
- Fun project!

## Alternatives

### Raspberry Shake

Professional-grade DIY seismograph:
- $300-500
- Much more sensitive
- Global network
- Research-quality data

Still DIY but much better!

## Legal & Safety

- Don't rely on DIY for safety
- Use official earthquake alerts
- Follow emergency procedures
- Practice earthquake preparedness

## Resources

- [USGS Earthquake Info](https://www.usgs.gov/natural-hazards/earthquake-hazards)
- [Raspberry Shake](https://raspberryshake.org/)
- [Seismic Waves](https://www.iris.edu/hq/inclass)
- [r/seismology](https://reddit.com/r/seismology)

## Real-World Results

DIY seismographs have detected:
- Major earthquakes 1000+ km away
- Local tremors
- Mining explosions
- Traffic patterns
- Building vibrations

Cool data for science and education!

🌍 Happy earthquake detecting!
