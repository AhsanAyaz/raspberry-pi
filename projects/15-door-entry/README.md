# 🚪 Door Entry System

RFID/NFC access control system with logging and notifications.

## Hardware

- RFID/NFC reader (RC522 or PN532)
- RFID cards/tags
- Electric strike or magnetic lock (optional)
- Relay module for lock control
- Buzzer for feedback
- LED indicators

## Wiring (RC522 RFID)

```
RC522 → Raspberry Pi
SDA  → GPIO 8 (CE0, Pin 24)
SCK  → GPIO 11 (SCLK, Pin 23)
MOSI → GPIO 10 (MOSI, Pin 19)
MISO → GPIO 9 (MISO, Pin 21)
IRQ  → Not connected
GND  → GND (Pin 6)
RST  → GPIO 25 (Pin 22)
3.3V → 3.3V (Pin 1)
```

Enable SPI:
```bash
sudo raspi-config
# Interface Options → SPI → Enable
```

## Features

- RFID card authentication
- User management
- Access logging
- Real-time notifications
- Time-based access
- Multiple users
- Admin cards
- Visitor passes
- Web interface
- Email/SMS alerts
- Failed attempt tracking
- Remote unlock

## Installation

```bash
pip3 install -r requirements.txt
python3 src/door_entry.py
```

## Configuration

```yaml
rfid:
  reader_type: "RC522"
  spi_bus: 0
  spi_device: 0

lock:
  gpio_pin: 17
  unlock_duration: 5  # seconds
  type: "strike"  # strike or magnetic

users:
  - name: "John Doe"
    card_id: "0A:B1:C2:D3"
    access_level: "admin"
    schedule: "always"

  - name: "Jane Smith"
    card_id: "1A:2B:3C:4D"
    access_level: "user"
    schedule: "weekdays_9to5"

schedules:
  always: "*"
  weekdays_9to5: "Mon-Fri 09:00-17:00"
  weekends: "Sat-Sun *"

notifications:
  email: "admin@example.com"
  notify_on:
    - "unauthorized_attempt"
    - "door_forced"
    - "after_hours_access"

logging:
  enabled: true
  file: "data/access_log.csv"
  retention_days: 90
```

## User Management

```bash
# Add new user
python3 src/manage_users.py --add "Name"
# Scan card when prompted

# List users
python3 src/manage_users.py --list

# Remove user
python3 src/manage_users.py --remove "Name"

# Grant admin access
python3 src/manage_users.py --admin "Name"
```

## Access Levels

- **Admin**: Full access, can add/remove users
- **User**: Normal access during allowed times
- **Visitor**: Temporary access with expiry
- **Maintenance**: Service access, logged separately

## Web Interface

Access at `http://raspberrypi.local:5000`

- Real-time access log
- Add/remove users
- View statistics
- Configure schedules
- Remote unlock
- System status

## Security Features

- Failed attempt lockout
- Anti-passback (optional)
- Duress PIN/card
- Door forced open alarm
- Access outside hours alert
- Card cloning detection
- Backup unlock code

## Notifications

Get notified on:
- Successful access
- Failed attempts
- Door forced open
- After-hours access
- System errors
- Low battery (if using battery backup)

## Lock Types

### Electric Strike
- Replaces existing strike plate
- Works with existing lock
- Fail-secure or fail-safe
- Cost: $30-100

### Magnetic Lock
- Surface mounted
- Holding force: 300-1200 lbs
- Fail-safe (unlocks on power loss)
- Cost: $40-150

### Smart Lock
- Replace entire lock
- Battery powered
- No wiring needed
- Cost: $100-300

## Legal Considerations

- Check local building codes
- Fire safety regulations
- Must allow exit without card (fire code)
- Data protection (GDPR/privacy)
- Install emergency manual override

## Use Cases

- Home access control
- Office entry
- Workshop security
- Gate control
- Storage room
- Apartment building
- Gym/club access
- Time tracking

## Advanced Features

- Camera integration (take photo on access)
- Facial recognition backup
- QR code access
- Mobile app control
- Bluetooth unlock
- PIN pad option
- Intercom integration
- Multiple readers
