# ✈️ ADS-B Flight Tracker

Track aircraft flying overhead in real-time using ADS-B radio signals!

## What is ADS-B?

**Automatic Dependent Surveillance-Broadcast (ADS-B):**
- Aircraft broadcast their position, altitude, speed
- Frequency: 1090 MHz
- Required on most commercial aircraft
- Public, unencrypted data
- Range: up to 250+ miles with good antenna

## Hardware

### Required
- **RTL-SDR USB dongle** (~$25-35)
  - RTL2832U chipset
  - R820T2 tuner
  - 1090 MHz capable
  - Recommended: FlightAware ProStick Plus

### Antenna Options

**Budget (~$10):**
- DIY coaxial collinear antenna
- Simple wire dipole

**Better (~$30-50):**
- Commercial 1090 MHz antenna
- Outdoor mounting recommended

**Best (~$100):**
- FlightAware antenna + filter
- Low-noise amplifier
- Professional mounting

## Installation

### Dump1090 (Most Popular)

```bash
# Install dependencies
sudo apt update
sudo apt install rtl-sdr librtlsdr-dev git cmake build-essential

# Install dump1090-fa (FlightAware version)
sudo apt install dump1090-fa

# Or build from source
git clone https://github.com/flightaware/dump1090.git
cd dump1090
make

# Start
./dump1090 --interactive --net --net-http-port 8080
```

Access web interface: `http://raspberrypi.local:8080`

### Alternative: dump1090-mutability

```bash
git clone https://github.com/mutability/dump1090.git
cd dump1090
make
./dump1090 --interactive --net
```

## First Run

```bash
# Test RTL-SDR
rtl_test

# Should see:
# Found 1 device(s):
#  0:  Realtek, RTL2838UHIDIR, SN: 00000001

# Start tracking
dump1090-fa --interactive --net
```

Visit `http://raspberrypi.local:8080` to see planes!

## Features

### Live Map
- Aircraft positions
- Flight paths
- Altitude
- Speed
- Heading
- Aircraft type
- Photos

### Data Displayed
- **Callsign**: Flight number
- **Altitude**: Feet or meters
- **Speed**: Knots or km/h
- **Heading**: Direction
- **Vertical rate**: Climbing/descending
- **Distance**: From your location
- **Squawk code**: Transponder code

## Web Interface

Beautiful real-time map showing:
- Aircraft icons (color-coded by altitude)
- Flight information table
- Range rings
- Your receiver location
- Statistics

## Feed to Flight Tracking Networks

Share your data and get benefits!

### FlightAware

```bash
# Install PiAware
sudo apt install piaware
sudo piaware-config -user YOUR_USERNAME
sudo systemctl restart piaware

# Claim receiver at flightaware.com
```

**Benefits:**
- Free FlightAware Enterprise account ($90/year value)
- See your receiver's stats
- Contribute to global flight tracking

### FlightRadar24

```bash
# Install FR24 Feeder
sudo bash -c "$(wget -O - https://repo-feed.flightradar24.com/install_fr24_rpi.sh)"

# Follow setup prompts
```

**Benefits:**
- Free FlightRadar24 Business account
- Enhanced features
- Historical data access

### ADS-B Exchange

```bash
# Install adsbexchange feeder
curl -L https://raw.githubusercontent.com/adsbxchange/adsb-exchange/master/install.sh | sudo bash
```

**Benefits:**
- Support open data
- Unfiltered tracking
- Military aircraft
- Contributing to community

## Antenna Building

### DIY Coaxial Collinear (Best DIY)

Materials:
- 50cm RG6 coaxial cable
- SO-239 connector or SMA adapter
- Solder

Steps:
1. Cut cable to precise lengths
2. Strip sections
3. Fold back shields
4. Solder connections
5. Seal with heat shrink

Gain: ~5-7 dBi
Cost: ~$10

[Detailed instructions online - search "coaxial collinear 1090"]

### Simple 1/4 Wave Ground Plane

Materials:
- SO-239 connector
- 4x  pieces of 69mm wire

Connect 4 wires at 45° angle to connector.
Simple but effective!

## Mounting

### Indoor
- Window facing sky
- As high as possible
- Away from electronics

### Outdoor
- Roof or high pole
- Clear view of sky
- Weatherproof enclosure
- Lightning protection

**Height matters:** Every foot higher = more range!

## Optimization

### Maximize Range

1. **Good antenna**: Proper length and type
2. **Height**: Mount as high as possible
3. **Clear view**: Minimize obstructions
4. **Good cable**: Short, low-loss coaxial
5. **Filter**: 1090 MHz bandpass filter
6. **LNA**: Low-noise amplifier (if far from antenna)

### Settings

```bash
# Increase gain (adjust based on your setup)
dump1090-fa --gain 40

# Find optimal gain
# - Too low: Weak signals
# - Too high: Overload, noise
# - Sweet spot: Usually 40-49 dB
```

## Statistics

### Track Your Performance

- **Messages/second**: How much data
- **Aircraft tracked**: Total count
- **Maximum range**: Furthest detected
- **Positions**: GPS locations received

### Graphs

Many feeders provide graphs:
- Aircraft over time
- Range analysis
- Message rate
- Signal strength

## Advanced Setup

### Multiple RTL-SDR Dongles

Track multiple frequencies:
- 1090 MHz (ADS-B)
- 978 MHz (UAT - USA)
- Plus other projects!

```bash
# Assign serial numbers
rtl_eeprom -d 0 -s 00001090
rtl_eeprom -d 1 -s 00000978

# Use specific dongle
dump1090 --device-index 00001090
```

### Filters

**Why filter?**
- Reduce interference
- Better signal/noise ratio
- Block strong signals from other frequencies

**Types:**
- Bandpass filter (1090 MHz only)
- LNA with built-in filter
- Cost: $20-50

### Combine Multiple Receivers

**Virtual Radar Server:**
- Combine data from multiple Pis
- Network setup
- Better coverage

## Mobile Apps

Many apps can connect to your Pi:

**iOS:**
- FlightRadar24
- Flightradar Live
- Plane Finder

**Android:**
- FlightRadar24
- Flightradar Live
- Plane Finder

Connect to: `http://YOUR_PI_IP:8080`

## Data Export

### JSON API

```bash
# Get aircraft data
curl http://localhost:8080/data/aircraft.json

# Example response:
{
  "aircraft": [
    {
      "hex": "abc123",
      "flight": "AAL123",
      "alt_baro": 35000,
      "gs": 450.5,
      "track": 270.5,
      "lat": 40.7128,
      "lon": -74.0060
    }
  ]
}
```

### Custom Applications

```python
import requests
import time

def get_aircraft():
    url = "http://localhost:8080/data/aircraft.json"
    response = requests.get(url)
    return response.json()['aircraft']

while True:
    planes = get_aircraft()
    print(f"Tracking {len(planes)} aircraft")
    time.sleep(5)
```

## Interesting Observations

### Aircraft Types
- Commercial airliners
- Private jets
- Cargo planes
- Helicopters (some)
- Medical helicopters
- Police helicopters
- Military (some)

### Special Callsigns
- Air Force One: Various codes
- Medical: "LIFE", "AIR EVAC"
- Military: "RCH" (Reach), "EVAC"
- Test flights: Often special codes

### Tracking Rare Aircraft
- Presidential aircraft
- Vintage warbirds
- Experimental aircraft
- Special liveries

## Range

Typical ranges:
- **Ground level**: 50-100 miles
- **5ft antenna**: 100-150 miles
- **Roof mounting**: 150-200 miles
- **High altitude aircraft**: 250+ miles

Record: 400+ miles with optimal setup!

## Legal & Privacy

### Legal
- ✅ **Legal worldwide**: Public data
- ✅ **No license required**
- ✅ **Passive reception only**
- ✅ **Encouraged by aviation community**

### Privacy
- Data is public (aircraft broadcast it)
- Commercial flights are public information
- Some private planes opt-out of websites
- Military may not transmit ADS-B

## Troubleshooting

**No aircraft detected**
- Check antenna connection
- Verify rtl-sdr working: `rtl_test`
- Check antenna type (must be 1090 MHz)
- Try different gain settings
- Check for nearby interference

**Low range**
- Improve antenna
- Mount higher
- Add filter
- Check coax cable quality
- Verify antenna tuning

**Many errors**
- Gain too high
- Interference from nearby electronics
- Poor antenna
- Add filter

## Cost Breakdown

### Minimum Setup
- RTL-SDR: $25
- DIY antenna: $10
- Total: **$35**

### Good Setup
- RTL-SDR: $30
- Outdoor antenna: $40
- Filter: $25
- Cables: $10
- Total: **$105**

### Excellent Setup
- FlightAware ProStick Plus: $70
- FlightAware antenna: $60
- Mounting hardware: $30
- Total: **$160**

## Community

Join the community:
- r/ADSB (Reddit)
- r/RTLSDR
- FlightAware forums
- Discord servers
- Local plane spotting groups

## Projects & Extensions

### Alert on Specific Aircraft

```python
def alert_on_aircraft(icao_code):
    # Alert when specific plane detected
    if plane['hex'] == icao_code:
        send_notification(f"Aircraft {icao_code} detected!")
```

### Statistics Dashboard

- Aircraft per day
- Busiest times
- Most common airlines
- Unique aircraft count
- Historical trends

### Sound Alerts

Play sound when:
- First plane detected
- Rare aircraft
- Military aircraft
- Low-flying planes

### Photography Trigger

Trigger camera when interesting aircraft detected!

## Educational Value

Learn about:
- Radio communication
- Aviation technology
- Geography (flight paths)
- Data visualization
- Programming
- Antenna design

## Fun Facts

- Aircraft transmit ADS-B twice per second
- You can track planes 200+ miles away
- Most commercial flights visible worldwide
- Data used for flight tracking websites
- Your receiver contributes to aviation safety!

## Resources

- [Dump1090 GitHub](https://github.com/flightaware/dump1090)
- [FlightAware](https://flightaware.com/)
- [FlightRadar24](https://flightradar24.com/)
- [ADS-B Exchange](https://adsbexchange.com/)
- [RTL-SDR Blog](https://www.rtl-sdr.com/)
- [r/ADSB](https://reddit.com/r/ADSB)

## Start Tracking! ✈️

One of the most rewarding Raspberry Pi projects!
Watch planes from around the world pass overhead.
Contribute to global flight tracking.
Learn about aviation and radio technology.

Happy plane spotting! 🛩️
