# 🚆 SL Trains Tracker with LED Alert

A fun Raspberry Pi project that tracks real-time train arrivals at Barkarby/Järfälla station and flashes an LED before trains arrive. Perfect for entertaining kids and never missing your train!

## 📋 Overview

This project uses the SL (Storstockholms Lokaltrafik) real-time API to monitor train arrivals and provides visual LED notifications. The LED starts flashing when a train is approaching (within 5 minutes).

## 🎯 Features

- Real-time train arrival tracking for Barkarby station
- LED flash alerts before train arrival (configurable timing)
- Supports multiple train lines and directions
- Web dashboard to view upcoming trains
- Logs train history
- Automatic error recovery and retry logic
- Configurable alert thresholds

## 🔧 Hardware Requirements

### Minimal Setup (LED only)
- Raspberry Pi (any model with GPIO)
- 1x LED (any color, red/green/yellow recommended)
- 1x 220Ω - 330Ω resistor
- 2x jumper wires (female-to-male or male-to-male)
- Breadboard (optional but recommended)

### Optional Additions
- Multiple LEDs for different lines/directions
- Buzzer for audio alerts
- Small OLED display for showing train times

## 🔌 Circuit Diagram

```
Raspberry Pi GPIO Layout:

    LED Circuit:
    GPIO 17 (Pin 11) ----[220Ω Resistor]----[LED]----GND (Pin 6)

    Note: LED long leg (anode) to resistor, short leg (cathode) to GND
```

### Wiring Instructions

1. **Connect the Resistor**: Insert the 220Ω resistor into the breadboard
2. **Connect the LED**:
   - Long leg (anode/+) to resistor
   - Short leg (cathode/-) to GND rail
3. **Connect GPIO Pin 17**: Wire from GPIO 17 (Physical Pin 11) to resistor
4. **Connect Ground**: Wire from any GND pin (e.g., Pin 6) to GND rail

## 📦 Software Requirements

- Python 3.7+
- pip3
- Internet connection

## 🚀 Installation

### Step 1: Get SL API Key

1. Visit [Trafiklab](https://www.trafiklab.se/)
2. Create a free account
3. Create a new project
4. Subscribe to **"SL Realtidsinformation 4"** API (free tier available)
5. Copy your API key

### Step 2: Find Your Station ID

Barkarby station Site ID: **1415** (Barkarby station - Mälarbanans)

Common stations in area:
- Barkarby: 1415
- Kallhäll: 1396
- Jakobsberg: 1384

### Step 3: Install the Project

```bash
cd ~/raspberry-pi/projects/01-sl-trains-tracker

# Install dependencies
pip3 install -r requirements.txt

# Copy configuration template
cp config.example.yml config.yml

# Edit configuration with your API key
nano config.yml
```

### Step 4: Configure

Edit `config.yml` and add your API key:

```yaml
sl_api:
  key: "YOUR_API_KEY_HERE"
  site_id: 1415  # Barkarby station

led:
  gpio_pin: 17
  alert_minutes: 5  # Flash LED when train is 5 min away

train_filter:
  lines: []  # Empty = all lines, or ["36", "40"] for specific lines
  directions: []  # Empty = both directions, or ["1"] for specific direction
```

### Step 5: Run

```bash
# Test run (shows train info without LED)
python3 src/train_tracker.py --test

# Run with LED alerts
sudo python3 src/train_tracker.py

# Run as background service
sudo python3 src/train_tracker.py --daemon
```

**Note**: `sudo` is required for GPIO access.

## 📁 Project Structure

```
01-sl-trains-tracker/
├── README.md
├── requirements.txt
├── config.example.yml
├── setup.sh
├── src/
│   ├── train_tracker.py       # Main application
│   ├── sl_api.py              # SL API client
│   ├── led_controller.py      # LED control logic
│   └── web_dashboard.py       # Optional web interface
└── systemd/
    └── sl-tracker.service     # Systemd service file
```

## 🎮 Usage

### Basic Operation

Once running, the tracker will:
1. Poll SL API every 30 seconds
2. Check for trains arriving within your threshold (default 5 minutes)
3. Flash the LED when trains are approaching
4. Stop flashing once the train has departed

### LED Flash Patterns

- **Slow flash (1 Hz)**: Train arriving in 5+ minutes
- **Fast flash (2 Hz)**: Train arriving in 2-5 minutes
- **Very fast flash (4 Hz)**: Train arriving in < 2 minutes
- **Solid on**: Train at station now
- **Off**: No trains within alert window

### Command Line Options

```bash
# Test mode (no LED, just print)
python3 src/train_tracker.py --test

# Custom config file
python3 src/train_tracker.py --config /path/to/config.yml

# Verbose logging
python3 src/train_tracker.py --verbose

# Web dashboard on port 8080
python3 src/train_tracker.py --web --port 8080
```

## 🌐 Web Dashboard

Access the dashboard at `http://raspberrypi.local:8080` (or your Pi's IP)

Features:
- Live train arrivals table
- Visual LED status indicator
- Train history log
- Configuration panel

## 🔄 Run at Startup (Optional)

To run automatically when your Pi boots:

```bash
# Copy service file
sudo cp systemd/sl-tracker.service /etc/systemd/system/

# Edit service to set correct paths
sudo nano /etc/systemd/system/sl-tracker.service

# Enable and start service
sudo systemctl enable sl-tracker.service
sudo systemctl start sl-tracker.service

# Check status
sudo systemctl status sl-tracker.service

# View logs
sudo journalctl -u sl-tracker.service -f
```

## 🐛 Troubleshooting

### LED not working
- Check wiring connections
- Verify GPIO pin number (BCM vs Board numbering)
- Ensure running with `sudo`
- Test LED with: `python3 -c "import RPi.GPIO as GPIO; GPIO.setmode(GPIO.BCM); GPIO.setup(17, GPIO.OUT); GPIO.output(17, True)"`

### No train data
- Verify API key is correct
- Check internet connection
- Verify site_id is correct for your station
- Check API quota (free tier: 10,000 calls/month = ~20 calls/day)

### API Errors
- **429 Too Many Requests**: Reduce polling frequency
- **401 Unauthorized**: Check API key
- **503 Service Unavailable**: SL API is down, will retry automatically

## 🎨 Customization Ideas

### Multiple Stations
Monitor multiple stations and use different colored LEDs

### Direction Specific
Use green LED for northbound, red for southbound

### Time-Based
Only activate during commute hours (7-9 AM, 4-7 PM)

### Add Buzzer
Alert audio notification in addition to LED

### LCD Display
Show train times on a small LCD screen

### Smart Home Integration
Trigger lights or announcements via Home Assistant

## 📊 API Information

### SL Realtidsinformation 4 API

**Endpoint**: `https://api.sl.se/api2/realtimedeparturesV4.json`

**Parameters**:
- `key`: Your API key
- `siteid`: Station ID (1415 for Barkarby)
- `timewindow`: Minutes to look ahead (default 60)

**Response**: JSON with train departures including:
- Line number
- Destination
- Expected departure time
- Display time (e.g., "3 min", "Now")

**Rate Limits**:
- Bronze (free): 10,000 calls/month
- Silver: 100,000 calls/month
- Gold: Unlimited

### Station IDs Near Barkarby/Järfälla

```
1415 - Barkarby
1396 - Kallhäll
1384 - Jakobsberg
1369 - Sundbybergs centrum
1383 - Bällsta bro
1080 - Stockholm C
```

Find more stations: [SL Station Lookup](https://www.trafiklab.se/api/trafiklab-apis/sl/stops-and-lines-2/)

## 🔐 Security Notes

- Keep your API key private (don't commit config.yml)
- Use `.gitignore` to exclude config files
- Consider using environment variables for production

## 📈 Future Enhancements

- [ ] Multiple station support
- [ ] Telegram/SMS notifications
- [ ] Historical data analysis
- [ ] Delay prediction ML model
- [ ] Integration with Google Calendar
- [ ] Voice announcements via speaker
- [ ] E-ink display showing schedule

## 📚 Resources

- [SL Trafiklab Documentation](https://www.trafiklab.se/api/trafiklab-apis/sl/)
- [Raspberry Pi GPIO Guide](https://www.raspberrypi.com/documentation/computers/os.html#gpio)
- [RPi.GPIO Documentation](https://sourceforge.net/p/raspberry-gpio-python/wiki/Home/)

## 🎉 Tips for Kids

To make this extra fun for your 4-year-old:

1. **Use a bright colored LED** (blue or green might be exciting)
2. **Add sound effects** using a buzzer
3. **Make it interactive** - add a button they can press to see next train
4. **Create a train drawing** on paper and place it near the Pi with the LED as a "signal light"
5. **Count down together** - "The train comes in 3 minutes!"
6. **Make it a learning moment** - teach them about time, schedules, and technology

## ❤️ Made for family fun!

Enjoy watching trains with your little one! 🚂

---

**Author**: Raspberry Pi Projects Collection
**Difficulty**: Beginner
**Time to Build**: 30 minutes
**Cost**: ~50 SEK (LED + resistor)
