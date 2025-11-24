# ⛅ Weather Station Dashboard

Display local weather using OpenWeatherMap API - no sensors needed!

## Features

- Current weather conditions
- 5-day forecast
- Temperature trends
- Weather alerts
- Sunrise/sunset times
- UV index and air quality
- Beautiful web dashboard
- Optional: Display on LCD/OLED

## Installation

1. Get free API key from [OpenWeatherMap](https://openweathermap.org/api)
2. Install dependencies:

```bash
pip3 install -r requirements.txt
cp config.example.yml config.yml
# Edit config.yml with your API key and city
python3 src/weather_dashboard.py
```

## Configuration

```yaml
api:
  key: "YOUR_API_KEY"
  city: "Stockholm"
  country: "SE"
  units: "metric"  # metric or imperial

update_interval: 600  # seconds (10 minutes)

display:
  web_port: 5000
  show_forecast: true
  show_alerts: true
```

## Usage

```bash
# Web dashboard
python3 src/weather_dashboard.py

# Console output
python3 src/weather_dashboard.py --console

# Update once
python3 src/weather_dashboard.py --once
```

Access dashboard: `http://raspberrypi.local:5000`

## Display Features

- Current temperature and "feels like"
- Humidity and pressure
- Wind speed and direction
- Cloud cover
- Precipitation probability
- Weather icons
- Historical data
- Customizable themes

## Optional Hardware

Add these for enhanced experience:
- **16x2 LCD**: Show temp/humidity
- **OLED display**: Graphical weather
- **LED strip**: Weather mood lighting
- **Speaker**: Weather announcements

## API Limits

Free tier: 60 calls/minute, 1M calls/month
Recommended: Update every 10-30 minutes
