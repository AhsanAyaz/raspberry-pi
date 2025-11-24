# 📶 WiFi Speed Monitor

Track internet speed over time - no external hardware needed!

## Overview

Monitor your internet connection speed and log results. Perfect for detecting ISP issues or optimizing your network.

## Features

- Periodic speed tests (download/upload/ping)
- Historical data logging
- Web dashboard with graphs
- Email alerts for slow speeds
- ISP performance reports
- Peak/off-peak analysis
- Speed trend analysis

## Installation

```bash
pip3 install -r requirements.txt
python3 src/speed_monitor.py
```

## Usage

```bash
# Run speed test once
python3 src/speed_monitor.py --once

# Continuous monitoring (every hour)
python3 src/speed_monitor.py

# With web dashboard
python3 src/speed_monitor.py --web

# Custom interval (every 30 minutes)
python3 src/speed_monitor.py --interval 30
```

## Configuration

```yaml
speed_test:
  interval: 60  # minutes
  servers: []  # Empty for auto, or specify server IDs

thresholds:
  download_min: 50  # Mbps
  upload_min: 10    # Mbps
  ping_max: 50      # ms

alerts:
  enabled: true
  email: "your@email.com"
```

## Web Dashboard

Access at `http://raspberrypi.local:8080`

- Real-time speed display
- 24-hour graph
- Weekly average
- Best/worst times
- ISP comparison data

## Use Cases

- Verify ISP speeds match your plan
- Identify slow periods
- Document issues for ISP support
- Optimize usage timing
- Monitor network upgrades

## Tips

- Tests use ~100MB data each
- Run from wired connection for accuracy
- Space tests 30+ min apart
- Keep Pi powered on 24/7
