# 🏠 Home Automation Hub

Central hub for controlling smart home devices using Home Assistant.

## Overview

Transform your Pi into a home automation hub compatible with hundreds of devices.

## Technologies

### Home Assistant
- Open source
- Huge device support
- Powerful automation
- Beautiful UI
- Active community

### Alternative: openHAB
- Java-based
- Vendor-neutral
- Rule engine
- Many bindings

## Installation

### Method 1: Home Assistant OS (Recommended)
```bash
# Flash Home Assistant OS to SD card
# Use Raspberry Pi Imager
# Select "Home Assistant"
```

### Method 2: Docker
```bash
# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Run Home Assistant
docker run -d \
  --name homeassistant \
  --privileged \
  --restart=unless-stopped \
  -v /home/pi/homeassistant:/config \
  -p 8123:8123 \
  homeassistant/home-assistant:stable
```

### Method 3: Python venv
```bash
pip3 install homeassistant
hass
```

## First Setup

1. Access `http://raspberrypi.local:8123`
2. Create admin account
3. Set location
4. Auto-discover devices
5. Configure integrations

## Supported Devices

### Lights
- Philips Hue
- IKEA Trådfri
- Xiaomi Yeelight
- Tuya/Smart Life
- DIY RGB LEDs (via GPIO)

### Switches & Plugs
- TP-Link/Kasa
- Sonoff
- Shelly
- Wemo

### Sensors
- Temperature/humidity
- Motion sensors
- Door/window contacts
- Water leak sensors
- Air quality

### Media
- Spotify
- Chromecast
- Apple TV
- Sonos
- Kodi

### Climate
- Nest
- Ecobee
- Generic thermostats

### Security
- Ring doorbell
- Arlo cameras
- Wyze
- Generic IP cameras

### Voice Assistants
- Amazon Alexa
- Google Assistant
- Apple HomeKit (via bridge)

## Integrations

Popular integrations:
- MQTT (for DIY devices)
- Zigbee (via USB dongle)
- Z-Wave (via USB dongle)
- Bluetooth
- HTTP/REST API
- IFTTT
- Node-RED

## Automation Examples

### Morning Routine
```yaml
automation:
  - alias: "Morning Routine"
    trigger:
      - platform: time
        at: "07:00:00"
    action:
      - service: light.turn_on
        entity_id: light.bedroom
      - service: media_player.play_media
        target:
          entity_id: media_player.kitchen
        data:
          media_content_type: "music"
```

### Lights on Motion
```yaml
automation:
  - alias: "Hallway Light"
    trigger:
      - platform: state
        entity_id: binary_sensor.hallway_motion
        to: "on"
    condition:
      - condition: sun
        after: sunset
    action:
      - service: light.turn_on
        entity_id: light.hallway
```

### Away Mode
```yaml
automation:
  - alias: "Away Mode Lights"
    trigger:
      - platform: state
        entity_id: group.family
        to: "not_home"
        for: "00:30:00"
    action:
      - service: light.turn_off
        entity_id: all
      - service: notify.mobile_app
        data:
          message: "All lights turned off - house empty"
```

## Dashboard Customization

### Lovelace UI
- Drag-and-drop cards
- Custom themes
- Conditional cards
- Picture elements
- Entity cards
- Graphs and history

### Mobile App
- iOS and Android apps
- Remote access
- Push notifications
- Location tracking
- Widgets

## Voice Control

### Via Alexa
1. Enable Home Assistant skill
2. Link account
3. Discover devices
4. Control via voice

### Via Google Assistant
1. Set up Google Assistant integration
2. Link account
3. Sync devices
4. Control via voice

## DIY Device Integration

Connect your own devices:

```python
# MQTT sensor example
sensor:
  - platform: mqtt
    name: "Living Room Temp"
    state_topic: "home/living_room/temperature"
    unit_of_measurement: "°C"
```

## Presence Detection

Track who's home:
- Phone ping
- WiFi detection
- Bluetooth tracking
- GPS location
- RFID tags

## Energy Monitoring

Track energy usage:
- Smart plugs with power monitoring
- Utility meter integration
- Solar panel monitoring
- Cost tracking
- Usage graphs

## Security

- HTTPS encryption
- User authentication
- Two-factor authentication
- API tokens
- Reverse proxy setup
- VPN access

## Remote Access

### Nabu Casa Cloud
- Official paid service ($6.5/month)
- Easy setup
- Secure
- Alexa/Google integration

### DIY Remote Access
- DuckDNS (free domain)
- Let's Encrypt (free SSL)
- Port forwarding
- Or VPN (WireGuard/OpenVPN)

## Hardware Add-ons

### USB Dongles
- **Zigbee**: Conbee II ($40)
- **Z-Wave**: Aeotec Z-Stick ($50)
- **Bluetooth**: Built-in on Pi 3+

### 433MHz RF
- Add 433MHz transceiver
- Control RF devices
- Cost: ~$5

## Backup

Regular backups:
```yaml
# Automatic backup addon
# Backup to:
# - Google Drive
# - Dropbox
# - Network share
# - Local USB drive
```

## Performance

For better performance:
- Use Pi 4 (4GB+ RAM)
- SSD instead of SD card
- Database on external storage
- Recorder history limits
- Exclude unused entities

## Community Resources

- [Home Assistant Forum](https://community.home-assistant.io/)
- [r/homeassistant](https://reddit.com/r/homeassistant)
- [YouTube tutorials](https://youtube.com)
- [Awesome HA](https://www.awesome-ha.com/)

## Cost Examples

### Starter Kit
- Raspberry Pi 4: $75
- Power supply: $10
- SD card: $10
- Zigbee dongle: $40
- **Total: ~$135**

### Devices to Control
- Smart bulbs: $10-50 each
- Smart plugs: $10-20 each
- Sensors: $10-30 each
- Can reuse existing devices!

## Use Cases

- Centralized device control
- Complex automations
- Energy saving
- Security monitoring
- Elderly care (fall detection, reminders)
- Custom notifications
- Data logging
- Integration with other projects
