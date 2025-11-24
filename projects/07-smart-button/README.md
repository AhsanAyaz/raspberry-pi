# 🔘 Smart Button Controller

Programmable physical buttons for custom actions - simple and powerful!

## Hardware

- Push buttons (momentary switches)
- 10kΩ pull-down resistors
- Jumper wires

## Wiring

```
Button Setup (with pull-down):
Button → GPIO 17 (Pin 11)
Button → GND (Pin 6)
(Internal pull-up used, no resistor needed)
```

## Features

- Multiple button support
- Short press / long press detection
- Double-click support
- Programmable actions
- Web configuration interface
- Integration with home automation
- Macro support

## Actions

Program buttons to:
- Send emails/notifications
- Control other GPIO devices
- Run shell commands
- Trigger webhooks
- Play sounds
- Control smart home devices
- Run Python scripts
- HTTP requests

## Installation

```bash
pip3 install -r requirements.txt
python3 src/smart_button.py
```

## Configuration

```yaml
buttons:
  - gpio: 17
    name: "Button 1"
    actions:
      short_press: "email"
      long_press: "shutdown"
      double_click: "screenshot"

actions:
  email:
    type: "email"
    to: "you@email.com"
    subject: "Button pressed!"

  shutdown:
    type: "command"
    command: "sudo shutdown -h now"
```

## Examples

### Email Notifier
Press button → Send email notification

### Music Controller
- Short: Play/Pause
- Long: Next track
- Double: Previous track

### Smart Home
- Button 1: Toggle lights
- Button 2: Set temperature
- Button 3: Arm security

### Work Timer
Press to start 25-min Pomodoro timer

## Use Cases

- Doorbell with notifications
- Quick notes/logging
- Emergency shutdown
- IoT device control
- Accessibility helper
- Quick commands
