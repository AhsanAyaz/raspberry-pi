# 🌡️ Smart Thermostat

Build your own smart thermostat with scheduling and remote control.

## Hardware

- DHT22 or BME280 temperature sensor
- Relay module (for HVAC control)
- Optional: LCD/OLED display
- Optional: IR blaster (for AC units)

## Wiring

```
DHT22 Temperature Sensor:
VCC  → 3.3V
DATA → GPIO 4
GND  → GND

Relay Module (for heater/AC):
VCC → 5V
GND → GND
IN1 → GPIO 17 (Heating)
IN2 → GPIO 27 (Cooling)

Warning: HVAC wiring can be dangerous!
Consult electrician for installation.
```

## Features

- Current temperature display
- Set target temperature
- Heating/cooling mode
- Auto mode with hysteresis
- Scheduling (different temps by time)
- Away mode
- Web interface
- Mobile app control
- Energy usage tracking
- Learning algorithms
- Weather integration
- Humidity control
- Multi-zone support

## Installation

```bash
pip3 install -r requirements.txt
python3 src/smart_thermostat.py
```

## Configuration

```yaml
sensors:
  - location: "living_room"
    type: "DHT22"
    gpio: 4

  - location: "bedroom"
    type: "BME280"
    address: 0x76

climate:
  system_type: "heat_cool"  # heat_only, cool_only, heat_cool
  heating_gpio: 17
  cooling_gpio: 27
  fan_gpio: 22

control:
  hysteresis: 0.5  # °C
  min_runtime: 300  # seconds
  min_cycle_time: 600  # seconds between cycles

default_settings:
  home:
    heat: 21  # °C
    cool: 24
  away:
    heat: 18
    cool: 27
  sleep:
    heat: 19
    cool: 25

schedule:
  weekdays:
    - time: "06:00"
      mode: "home"
    - time: "09:00"
      mode: "away"
    - time: "17:00"
      mode: "home"
    - time: "22:00"
      mode: "sleep"

  weekends:
    - time: "08:00"
      mode: "home"
    - time: "23:00"
      mode: "sleep"

weather:
  enabled: true
  api_key: "YOUR_API_KEY"
  location: "Stockholm"
```

## Safety Features

### Critical Safety
- Temperature limits (min/max)
- Freeze protection
- Overheat protection
- Sensor failure detection
- Emergency manual override

### System Protection
- Minimum runtime (prevent short cycling)
- Compressor protection delay
- Filter change reminder
- Error logging

```yaml
safety:
  temp_min: 10  # °C
  temp_max: 30
  sensor_timeout: 300  # seconds
  emergency_mode: "heat"  # If sensor fails
```

## Control Logic

### Heating Mode
```python
if current_temp < (target_temp - hysteresis):
    turn_on_heating()
elif current_temp > (target_temp + hysteresis):
    turn_off_heating()
```

### Auto Mode
```python
if current_temp < (target_heat - hysteresis):
    turn_on_heating()
elif current_temp > (target_cool + hysteresis):
    turn_on_cooling()
else:
    turn_off_all()
```

## Web Interface

Access at `http://raspberrypi.local:5000`

Features:
- Current temperature display
- Set temperature slider
- Mode selection (heat/cool/auto/off)
- Schedule configuration
- Energy usage graphs
- System status
- Temperature history

## Mobile App

Options:
1. Progressive Web App (PWA)
2. Home Assistant app
3. Telegram bot
4. Custom Android/iOS app

## Scheduling

### Time-based
Set different temperatures for:
- Morning
- Day
- Evening
- Night

### Day-based
Different schedules for:
- Weekdays
- Weekends
- Holidays

### Occupancy-based
- Home mode
- Away mode
- Vacation mode
- Guest mode

## Smart Features

### Learning
- Track when people are home
- Learn preferred temperatures
- Optimize for energy savings

### Weather Integration
- Adjust for outdoor temperature
- Pre-heat/cool based on forecast
- Skip heating on sunny days

### Geofencing
- Detect when you leave home
- Activate home mode when approaching
- Use phone location

### Energy Optimization
```python
# Use weather forecast
if tomorrow_low < 5:
    maintain_higher_overnight_temp()

# Avoid peak hours
if utility_rate == "peak":
    reduce_target_temp()
```

## HVAC System Types

### Forced Air Furnace
- Relay controls furnace
- Simple on/off
- May need C-wire

### Central AC
- Relay for compressor
- Relay for fan
- Cooling only

### Heat Pump
- Reversing valve
- More complex control
- Heating and cooling

### Mini-Split
- IR control
- Or direct wiring
- Per-room zones

### Electric Baseboard
- Individual relays per room
- Zone control
- Simple control

## Multi-Zone Control

```yaml
zones:
  - name: "Living Room"
    sensor: "living_room"
    heating_gpio: 17

  - name: "Bedroom"
    sensor: "bedroom"
    heating_gpio: 27

  - name: "Office"
    sensor: "office"
    heating_gpio: 22
```

## Energy Monitoring

Track:
- Runtime hours
- Cycles per day
- Temperature vs outdoor temp
- Cost estimation
- Efficiency score

```python
# Calculate cost
runtime_hours = heating_minutes / 60
cost = runtime_hours * kwh_rate * heater_wattage / 1000
```

## Integration

### Home Assistant
```yaml
climate:
  - platform: mqtt
    name: "Smart Thermostat"
    modes: ["heat", "cool", "auto", "off"]
    temperature_command_topic: "thermostat/target"
    current_temperature_topic: "thermostat/current"
```

### Google Home/Alexa
- "Set temperature to 21 degrees"
- "What's the temperature?"
- "Turn on heat"

### IFTTT
- "If I leave home, set away mode"
- "If tomorrow is cold, preheat early"

## Display Options

### LCD Display (16x2)
```
┌──────────────────┐
│ Home   21.5°C    │
│ Target 21°C  🔥  │
└──────────────────┘
```

### OLED Display (128x64)
```
┌────────────────────────┐
│  🏠 LIVING ROOM        │
│                        │
│    21.5°C → 21.0°C    │
│                        │
│  Mode: Heating         │
│  ███████░░░░░  60%     │
└────────────────────────┘
```

## Sensors

### Temperature Sensors
- **DHT22**: ±0.5°C, $3
- **BME280**: ±1°C + humidity, $5
- **DS18B20**: ±0.5°C, waterproof, $3
- **SHT31**: ±0.3°C, $8

### Multiple Sensors
Average readings from multiple locations:
```python
temps = [sensor1.read(), sensor2.read(), sensor3.read()]
current_temp = sum(temps) / len(temps)
```

## Wiring to HVAC

**⚠️ DANGER: Improper wiring can damage HVAC or cause fire!**

Common wire codes:
- R (Red): 24V power
- C (Blue): Common/return
- W (White): Heat
- Y (Yellow): Cool
- G (Green): Fan

Use relay to switch these signals.
**Hire electrician if unsure!**

## Cost Savings

Studies show smart thermostats save:
- 10-15% on heating
- 10-12% on cooling
- Average: $150/year

DIY cost: ~$50-100

Payback period: < 1 year!

## Advantages Over Commercial

### Nest/Ecobee Cost
- $250-300 new

### DIY Advantages
- Cheaper
- Fully customizable
- No subscriptions
- Privacy (no cloud)
- Learning project
- Integrate with other projects

## Disadvantages

- No warranty
- You maintain it
- Installation complexity
- Safety responsibility

## Use Cases

- Home climate control
- Vacation home
- Workshop/garage
- Greenhouse
- Server room cooling
- Aquarium temperature
- Reptile enclosure
