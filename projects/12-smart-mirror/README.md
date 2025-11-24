# 🪞 Smart Mirror Display

Display time, weather, news, and more on a mirror overlay.

## Hardware

- Monitor or small LCD display
- Two-way mirror or mirror film
- Frame (wood/acrylic)
- Optional: Touch sensor

## Display Info

- Current time and date
- Weather forecast
- Calendar events
- News headlines
- Inspirational quotes
- Traffic updates
- Crypto prices
- Calendar reminders
- Custom widgets

## Software Stack

- Chromium in kiosk mode
- Custom web dashboard
- Auto-refresh
- Modular widgets

## Installation

```bash
pip3 install -r requirements.txt
python3 src/smart_mirror.py

# Access web interface
# Configure fullscreen browser for mirror
```

## Web Dashboard

HTML/CSS/JavaScript dashboard:
- Responsive design
- Dark background (for mirror)
- Large, readable fonts
- Customizable layout
- Widget system

## Configuration

```yaml
display:
  fullscreen: true
  rotation: 0
  brightness: 80

widgets:
  - type: time
    format: "24h"
    position: "top-center"

  - type: weather
    api_key: "YOUR_KEY"
    location: "Stockholm"
    position: "top-right"

  - type: news
    source: "bbc"
    count: 5
    position: "bottom-left"

  - type: calendar
    ical_url: "YOUR_CALENDAR"
    position: "left-center"
```

## Building the Mirror

### Materials
- 19-24" monitor
- Two-way acrylic mirror
- Picture frame
- Black backing
- Mounting hardware

### Assembly
1. Remove monitor bezel
2. Mount monitor in frame
3. Attach mirror to front
4. Add Pi behind monitor
5. Cable management
6. Mount on wall

## Cost Estimate

- Monitor: $50-100 (used)
- Mirror film: $20-30
- Frame: $30-50 (DIY)
- Total: ~$100-180

## Widgets Available

- Time/Date
- Weather
- Calendar
- News
- Stocks
- Crypto
- Traffic
- Compliments
- To-Do List
- Family photos

## Touch Control

Add IR touch frame for interaction:
- Swipe between views
- Tap for details
- Voice control integration

## Power Saving

- Motion sensor to wake display
- Auto-dim at night
- Sleep schedule

## Similar Projects

- MagicMirror² (popular framework)
- SmartMirror by HanSolo
- Custom React/Vue dashboard
