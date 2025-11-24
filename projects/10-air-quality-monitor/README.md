# 🌫️ Air Quality Monitor

Monitor PM2.5, CO2, and VOC levels for healthy indoor air.

## Hardware Options

### Budget Option (~$20)
- **MQ-135** Air Quality Sensor (VOC, CO2 approximate)
- MCP3008 ADC (for analog reading)

### Better Option (~$40)
- **PMS5003** Particulate Matter Sensor (PM2.5, PM10)
- UART connection

### Best Option (~$80)
- **SCD30** CO2 Sensor (accurate CO2)
- **PMS5003** PM sensor
- Combined environmental monitoring

## Features

- Real-time air quality monitoring
- PM2.5, PM10 particulate matter
- CO2 levels
- VOC (volatile organic compounds)
- Temperature & humidity
- Air quality index (AQI)
- Historical trends
- Alerts for poor air
- Web dashboard
- Integration with home automation

## Wiring (PMS5003)

```
PMS5003 → Raspberry Pi
VCC (Pin 1) → 5V
GND (Pin 2) → GND
TX  (Pin 4) → GPIO 15 (RXD)
RX  (Pin 5) → GPIO 14 (TXD)
```

Enable UART:
```bash
sudo raspi-config
# Interface Options → Serial Port
# Login shell: No, Hardware: Yes
```

## Installation

```bash
pip3 install -r requirements.txt
python3 src/air_quality.py
```

## Usage

```bash
# Start monitoring
python3 src/air_quality.py

# With web dashboard
python3 src/air_quality.py --web

# Single reading
python3 src/air_quality.py --once
```

## Air Quality Index (AQI)

```
0-50:   Good (Green)
51-100: Moderate (Yellow)
101-150: Unhealthy for sensitive (Orange)
151-200: Unhealthy (Red)
201-300: Very Unhealthy (Purple)
301+:   Hazardous (Maroon)
```

## Configuration

```yaml
sensor:
  type: "PMS5003"
  port: "/dev/ttyAMA0"
  read_interval: 60

alerts:
  pm25_threshold: 35  # μg/m³
  co2_threshold: 1000  # ppm
  voc_threshold: 500   # ppb

logging:
  enabled: true
  file: "data/air_quality.csv"
```

## Health Guidelines

### PM2.5 Levels (μg/m³)
- 0-12: Good
- 12-35: Moderate
- 35-55: Unhealthy for sensitive
- 55+: Unhealthy

### CO2 Levels (ppm)
- < 800: Excellent
- 800-1000: Good
- 1000-1500: Acceptable
- 1500+: Poor (ventilate!)

## Improving Air Quality

- Open windows for ventilation
- Use air purifier
- Remove pollution sources
- Indoor plants
- Regular cleaning
- Control humidity (30-50%)

## Use Cases

- Home air quality monitoring
- Bedroom sleep quality
- Kitchen cooking ventilation
- Office CO2 levels
- Allergy management
- Smart home integration
- HVAC control automation
