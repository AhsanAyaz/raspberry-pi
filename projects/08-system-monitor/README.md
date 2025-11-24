# 🖥️ System Monitor Display

Monitor Raspberry Pi system stats - CPU, RAM, temperature, disk usage.

## Features (No External Hardware!)

- CPU usage and frequency
- RAM usage
- Disk space
- CPU temperature
- Network traffic
- Process monitoring
- Web dashboard
- Optional: OLED display
- Historical graphs
- Alerts on high usage

## Installation

```bash
pip3 install -r requirements.txt
python3 src/system_monitor.py
```

## Usage

```bash
# Console output
python3 src/system_monitor.py --console

# Web dashboard
python3 src/system_monitor.py --web

# With OLED display
python3 src/system_monitor.py --oled
```

Web dashboard: `http://raspberrypi.local:5000`

## Monitoring

- **CPU**: Usage %, frequency, cores
- **Memory**: Used/Total RAM, swap
- **Disk**: Used/free space, read/write
- **Temperature**: CPU temp with warnings
- **Network**: Bandwidth usage
- **Processes**: Top processes by CPU/RAM

## Alerts

Configure thresholds:
```yaml
alerts:
  cpu_percent: 80
  memory_percent: 85
  temperature_c: 70
  disk_percent: 90
```

## Optional Hardware

- **128x64 OLED**: Real-time display
- **16x2 LCD**: Basic stats
- **LEDs**: Status indicators

## Display on OLED

Connect I2C OLED (SSD1306):
```
VCC → Pin 1 (3.3V)
GND → Pin 6 (GND)
SCL → Pin 5 (GPIO 3)
SDA → Pin 3 (GPIO 2)
```

Enable I2C:
```bash
sudo raspi-config
# Interface Options → I2C → Enable
```

## Use Cases

- Performance monitoring
- Detect memory leaks
- Temperature monitoring
- Storage alerts
- Network bandwidth tracking
- Troubleshooting
