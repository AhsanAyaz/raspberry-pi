# 💡 LED Mood Light

RGB LED controller with web interface - create ambient lighting effects.

## Hardware

- RGB LED (common cathode) or WS2812B LED strip
- 3x 220Ω resistors (for RGB LED)
- Jumper wires

## Wiring (RGB LED)

```
RGB LED:
- Red   → GPIO 17 (Pin 11) → [220Ω] → LED
- Green → GPIO 27 (Pin 13) → [220Ω] → LED
- Blue  → GPIO 22 (Pin 15) → [220Ω] → LED
- Common Cathode → GND
```

## Features

- Web-based color picker
- Predefined color themes
- Smooth color transitions
- Breathing effects
- Rainbow cycling
- Music reactive mode (with microphone)
- Schedule-based lighting
- Voice control integration

## Installation

```bash
pip3 install -r requirements.txt
python3 src/mood_light.py
```

Access web interface: `http://raspberrypi.local:5000`

## Effects

- **Solid**: Single color
- **Breathe**: Pulse effect
- **Rainbow**: Cycle through colors
- **Fire**: Flickering flames
- **Ocean**: Blue-green waves
- **Sunset**: Warm color fade
- **Custom**: Program your own

## Usage

```bash
# Start with web interface
python3 src/mood_light.py

# Set color via CLI
python3 src/mood_light.py --color ff0000

# Rainbow effect
python3 src/mood_light.py --effect rainbow

# Schedule (sunset colors at evening)
python3 src/mood_light.py --schedule sunset 18:00
```
