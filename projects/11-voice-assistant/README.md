# 🎙️ Voice Assistant

Build your own offline voice assistant using speech recognition.

## Hardware

- USB Microphone or USB sound card + mic
- Speaker (3.5mm audio jack or USB)

## Features

- Wake word detection ("Hey Pi")
- Offline speech recognition
- Custom voice commands
- Text-to-speech responses
- Control GPIO devices
- Weather queries
- Timer/alarm functions
- Smart home integration
- Music playback control
- Wikipedia queries

## Installation

```bash
# Install system dependencies
sudo apt-get install -y portaudio19-dev python3-pyaudio espeak

pip3 install -r requirements.txt

# Download offline models
python3 setup_models.py
```

## Usage

```bash
# Start assistant
python3 src/voice_assistant.py

# Test microphone
python3 src/test_mic.py

# Custom wake word
python3 src/voice_assistant.py --wake-word "computer"
```

## Voice Commands

Configure in `commands.yml`:

```yaml
commands:
  "turn on light":
    action: gpio_on
    pin: 17

  "what time is it":
    action: speak_time

  "weather":
    action: get_weather

  "play music":
    action: play_music

  "set timer * minutes":
    action: set_timer
```

## Technologies

- **Speech Recognition**: Vosk (offline)
- **Wake Word**: Porcupine or Snowboy
- **Text-to-Speech**: espeak or Google TTS
- **NLP**: Simple pattern matching or spaCy

## Configuration

```yaml
audio:
  sample_rate: 16000
  chunk_size: 8000

wake_word:
  enabled: true
  keyword: "hey pi"
  sensitivity: 0.5

speech:
  language: "en-US"
  model: "vosk-model-small-en-us-0.15"

responses:
  tts_engine: "espeak"
  voice: "en+f3"
  speed: 150
```

## Custom Commands

Add your own commands:

```python
@command("turn on {device}")
def control_device(device):
    if device == "light":
        GPIO.output(17, GPIO.HIGH)
        return f"{device} turned on"
```

## Privacy

- Fully offline operation
- No cloud services
- No data collection
- Local processing only

## Limitations

- Offline models less accurate than cloud
- Limited vocabulary
- English primary support
- Requires quiet environment

## Improvements

- Add noise cancellation
- Train custom wake word
- Multi-language support
- Context awareness
- Learning user preferences
- Integration with ChatGPT API
