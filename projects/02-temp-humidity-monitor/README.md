# 🌡️ Temperature & Humidity Monitor

Monitor and log environmental temperature and humidity using DHT11/DHT22 sensors.

## Overview

Track temperature and humidity in your home with data logging, alerting, and web visualization.

## Hardware Required

- **DHT11** or **DHT22** sensor (~$3-5)
- 3x jumper wires
- 10kΩ resistor (optional, usually built-in to modules)

## Wiring

```
DHT22 Sensor:
- VCC  → Pin 1 (3.3V)
- DATA → Pin 7 (GPIO 4)
- GND  → Pin 6 (GND)
```

## Features

- Real-time temperature and humidity monitoring
- Data logging to CSV
- Web dashboard with graphs
- Email/SMS alerts for thresholds
- Historical data analysis
- Export data as JSON/CSV

## Installation

```bash
cd ~/raspberry-pi/projects/02-temp-humidity-monitor
pip3 install -r requirements.txt
cp config.example.yml config.yml
python3 src/monitor.py
```

## Usage

```bash
# Run monitor
python3 src/monitor.py

# With web dashboard
python3 src/monitor.py --web

# One-time reading
python3 src/monitor.py --once
```

## Configuration

Edit `config.yml`:

```yaml
sensor:
  type: "DHT22"  # or DHT11
  gpio_pin: 4
  read_interval: 60  # seconds

alerts:
  temp_high: 30  # °C
  temp_low: 15   # °C
  humidity_high: 80  # %
  humidity_low: 30   # %
```

## Web Dashboard

Access at `http://raspberrypi.local:5000`

Features:
- Live readings
- Historical graphs (24h, 7d, 30d)
- Min/max/average statistics
- Export data

## Troubleshooting

**Sensor not detected:**
- Check wiring
- Verify GPIO pin number
- Try different GPIO pin
- Check sensor with multimeter

**Inconsistent readings:**
- DHT11/22 can be unreliable
- Add 0.1μF capacitor between VCC and GND
- Increase read_interval

## Tips

- DHT22 more accurate than DHT11
- Place sensor away from heat sources
- Good ventilation improves accuracy
- Calibrate against known thermometer
