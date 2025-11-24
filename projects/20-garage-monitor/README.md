# 🚗 Garage Door Monitor & Controller

Monitor and control garage door remotely with smartphone notifications.

## Hardware

- Magnetic reed switch (door sensor)
- Relay module (for door opener)
- Optional: Ultrasonic sensor (car presence)
- Optional: Camera (security)

## Wiring

```
Reed Switch (Door Sensor):
One terminal → GPIO 17
Other terminal → GND
(Enable internal pull-up in code)

Relay (Door Opener):
VCC → 5V
GND → GND
IN → GPIO 27

Connect relay NO and COM to garage door
opener button terminals (parallel wiring)
```

## Features

- Real-time door status (open/closed)
- Remote open/close via web/app
- Smartphone notifications
- Open duration tracking
- Auto-close after X minutes
- Schedule (close at night)
- Car presence detection
- Security camera integration
- Temperature monitoring
- History log

## Installation

```bash
pip3 install -r requirements.txt
python3 src/garage_monitor.py
```

## Configuration

```yaml
door_sensor:
  gpio: 17
  type: "reed_switch"
  closed_state: false  # True if closed = HIGH

door_opener:
  gpio: 27
  pulse_duration: 0.5  # seconds (simulate button press)

car_sensor:
  enabled: true
  type: "ultrasonic"
  trigger_gpio: 23
  echo_gpio: 24
  distance_threshold: 100  # cm

notifications:
  email: "you@email.com"
  telegram:
    enabled: true
    bot_token: "YOUR_TOKEN"
    chat_id: "YOUR_CHAT_ID"

  events:
    - door_opened
    - door_closed
    - door_open_too_long  # > 30 min
    - opened_at_night     # After 10pm

auto_close:
  enabled: true
  timeout: 1800  # 30 minutes
  skip_if_car_present: true

schedule:
  - time: "22:00"
    action: "close"
    days: "all"

security:
  camera_snapshot: true
  log_all_events: true
  require_pin: true
  pin: "1234"
```

## Web Interface

Access at `http://raspberrypi.local:5000`

Features:
- Door status indicator
- Open/Close button
- Car presence indicator
- Temperature display
- Event history
- Camera live view
- Settings

## Smartphone Control

### Progressive Web App
- Install as app on phone
- Push notifications
- Works on iOS/Android

### Telegram Bot
Commands:
- /status - Door status
- /open - Open door
- /close - Close door
- /photo - Take snapshot
- /history - Recent events

### SMS Control (via Twilio)
Text commands:
- STATUS
- OPEN
- CLOSE

## Notifications

Get alerted when:
- Door opens
- Door closes
- Door left open > 30 min
- Door opened at unusual time
- Car arrives/leaves
- Movement detected
- Temperature too hot/cold

## Safety Features

### Door Safety
- Never close if obstacle detected
- Camera check before closing
- Warning before auto-close
- Manual override always available
- Safety beam integration

### Security
- PIN code protection
- Rate limiting
- Failed attempt logging
- Geofencing (only open near home)
- Two-factor authentication

## Car Presence Detection

### Ultrasonic Sensor
```python
def measure_distance():
    # Trigger pulse
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    # Measure echo
    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()

    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()

    distance = (pulse_end - pulse_start) * 17150
    return round(distance, 2)
```

### Alternative: Pressure Mat
- Place mat in parking spot
- Detects car weight
- Very reliable

### Alternative: Camera + AI
- Computer vision
- Detect car presence
- Most advanced

## Integration

### Home Assistant
```yaml
cover:
  - platform: mqtt
    name: "Garage Door"
    state_topic: "garage/door/state"
    command_topic: "garage/door/command"
    availability_topic: "garage/availability"
    qos: 0
    retain: true

binary_sensor:
  - platform: mqtt
    name: "Car Present"
    state_topic: "garage/car/state"
```

### Google Home
- "Is the garage door open?"
- "Open garage door"
- "Close garage door"

### Alexa
- "Alexa, is my garage open?"
- "Alexa, open garage door"

## Advanced Features

### Learning
- Track typical usage patterns
- Alert on unusual activity
- Predict when you'll arrive

### Weather Integration
- Don't auto-close if rain expected
- Alert if door open during storm

### Package Delivery
- Camera snapshot when opened
- Alert specific times
- Log delivery attempts

### Security

 Mode
- Alert on any door activity
- Disable remote opening
- Require PIN + 2FA

## Camera Integration

### Snapshot on Events
- Save photo when door opens
- Before auto-close
- On request

### Live View
- View camera in web interface
- Motion detection
- Night vision

### Recording
- Record when door opens
- Motion-triggered recording
- Cloud backup

## Temperature Monitoring

Monitor garage temp:
- Alert if freezing
- Alert if too hot
- Track seasonal patterns
- Control heater/fan

## History & Analytics

Track:
- Open/close count per day
- Average open duration
- Peak usage times
- Unusual events

Export reports:
- Daily summary
- Weekly statistics
- Monthly analysis

## Power Backup

Recommended setup:
- UPS for Pi
- Battery backup
- Continue monitoring on power loss
- Alert on power failure

## Installation Tips

### Mounting
- Mount Pi in weatherproof box
- Away from moisture
- Good WiFi signal
- Near power outlet

### Wiring
- Use shielded cable for sensor
- Proper gauge for relay
- Cable management
- Label all wires

### Testing
1. Test sensor alignment
2. Verify relay operation
3. Test notifications
4. Check auto-close
5. Verify safety features

## Troubleshooting

**Sensor shows wrong state**
- Adjust magnet position
- Check pull-up resistor
- Verify closed_state config

**Relay doesn't trigger opener**
- Check parallel wiring
- Test pulse duration
- Verify voltage
- Check opener compatibility

**False car detection**
- Adjust distance threshold
- Check sensor alignment
- Filter readings (average)

## Safety Warnings

⚠️ **Important Safety Notes:**
- Test thoroughly before relying on auto-close
- Manual override must always work
- Don't disable safety sensors
- Follow local building codes
- Consider liability
- Test emergency stop

## Legal Considerations

- Check homeowner insurance
- Local building codes
- HOA regulations
- Liability concerns
- Safety standards

## Cost Estimate

- Reed switch: $2
- Relay module: $3
- Ultrasonic sensor: $3
- Webcam: $15 (optional)
- Case/mounting: $10
- **Total: ~$20-35**

## Commercial Alternatives

- MyQ: $30
- Chamberlain: $40
- Garageio: $100

DIY advantages:
- Cheaper
- No subscriptions
- Full control
- Privacy
- Customizable

## Use Cases

- Convenience (remote control)
- Security (alerts, logging)
- Safety (auto-close)
- Energy (close to keep warm/cool)
- Package delivery monitoring
- Guest access
- Integration with smart home
