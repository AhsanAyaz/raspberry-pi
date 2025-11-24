# 📻 FM Radio Transmitter

Broadcast audio over FM radio - create your own radio station!

## ⚠️ Legal Warning

**IMPORTANT:** Broadcasting on FM frequencies is **regulated** in most countries!

- **USA**: Illegal without FCC license (except very low power)
- **EU**: Illegal without license
- **Most countries**: Requires license for anything beyond ~10 meters range

**Legal uses:**
- Personal use within your property
- Very short range (few meters)
- Testing/education only
- Licensed amateur radio frequencies

**Check your local laws before transmitting!**

## How It Works

The Raspberry Pi has a hardware hack that allows it to modulate the GPIO pin at FM radio frequencies. Originally discovered for generating precise clock signals, it can be repurposed for FM transmission.

## Hardware Requirements

- Raspberry Pi (any model)
- Antenna wire (20cm-70cm copper wire)
- Audio source (MP3 files, microphone, etc.)

## Antenna

**Simple Wire Antenna:**
- 20cm wire for 100 MHz
- 70cm wire for better range
- Connect to GPIO 4 (Pin 7)

**Calculation:**
Optimal length = 75 / frequency (MHz)
- For 100 MHz: 75/100 = 75cm (full wave) or 18.75cm (quarter wave)

## Installation

### PiFM (Simple)

```bash
# Download
wget http://omattos.com/pifm.tar.gz
tar -xzf pifm.tar.gz

# Broadcast WAV file
sudo ./pifm sound.wav 100.0

# 100.0 = frequency in MHz
```

### FM_Transmitter (Better Quality)

```bash
# Install
sudo apt install git make gcc g++
git clone https://github.com/markondej/fm_transmitter
cd fm_transmitter
make

# Broadcast MP3
sudo ./fm_transmitter -f 100.0 music.mp3

# Broadcast WAV
sudo ./fm_transmitter -f 100.0 sound.wav
```

### PiFmRds (Best - with RDS)

```bash
# Install
sudo apt install libsndfile1-dev
git clone https://github.com/ChristopheJacquet/PiFmRds.git
cd PiFmRds/src
make

# Broadcast with RDS (station name)
sudo ./pi_fm_rds -freq 100.0 -audio sound.wav -ps "My Radio" -rt "Now Playing: My Song"
```

## Usage Examples

### Broadcast Music

```bash
# Single file
sudo ./fm_transmitter -f 100.0 song.mp3

# Loop playlist
while true; do
    for file in /home/pi/music/*.mp3; do
        sudo ./fm_transmitter -f 100.0 "$file"
    done
done
```

### Live Streaming

```bash
# Stream internet radio to FM
sudo apt install ffmpeg
ffmpeg -i http://stream.example.com/radio.mp3 -f wav - | sudo ./fm_transmitter -f 100.0 -
```

### Microphone to FM

```bash
# Record from mic and transmit
arecord -D plughw:1,0 -f cd -t wav - | sudo ./fm_transmitter -f 100.0 -
```

### Text-to-Speech FM Station

```bash
# Install espeak
sudo apt install espeak

# Speak text over FM
espeak "Hello from Raspberry Pi FM" --stdout | sudo ./fm_transmitter -f 100.0 -
```

## RDS (Radio Data System)

Display text on FM radio screens:

- **PS**: Station name (8 chars)
- **RT**: Radio text (64 chars)
- **PTY**: Program type
- **PI**: Station ID

```bash
sudo ./pi_fm_rds \
    -freq 100.0 \
    -audio music.wav \
    -ps "RPi FM" \
    -rt "Raspberry Pi Radio Station" \
    -pty 10 \
    -pi 0x1234
```

## Configuration

### Choose Frequency

Find unused frequency:
- Use FM radio to scan
- Avoid: 88-108 MHz (commercial stations)
- Try: Edges of band (87.5, 107.9)
- Or: Between stations

### Adjust Audio Quality

```bash
# Higher quality (more processing)
sudo ./fm_transmitter -f 100.0 -r 22050 music.wav

# Mono (better range)
sudo ./fm_transmitter -f 100.0 -m music.wav
```

## Range

Factors affecting range:
- **Antenna length**: Longer = better
- **Frequency**: Lower = longer range
- **Power**: Pi limited to ~10mW
- **Environment**: Buildings reduce range
- **Interference**: Other stations nearby

**Typical ranges:**
- No antenna: 1-5 meters
- Short wire (20cm): 10-30 meters
- Optimized antenna (75cm): 50-100 meters
- Good conditions: Up to 200 meters

## Advanced Antenna

### Dipole Antenna

```
     |
     | 75cm wire
     |
  [GPIO 4]
     |
     | 75cm wire
     |
```

Better performance than simple wire.

### Ground Plane

Connect ground wires to GND for better signal.

## Signal Quality

### Improve Audio

```bash
# Normalize audio levels
sudo apt install sox
sox input.mp3 -c 1 -r 22050 output.wav

# Compress dynamic range
sox input.mp3 output.wav compand 0.3,1 6:-70,-60,-20 -5 -90 0.2
```

### Stereo Broadcasting

```bash
# Enable stereo
sudo ./pi_fm_rds -freq 100.0 -audio stereo.wav -stereo
```

## Power Considerations

- FM transmission uses CPU
- Pi may heat up
- Use heatsink
- Monitor temperature: `vcgencmd measure_temp`

## Use Cases (Legal)

### Personal
- Car FM transmitter (short range)
- Wireless audio to old radios
- Whole-home audio distribution
- Exercise bike audio

### Educational
- Learn about radio
- Physics demonstrations
- Signal processing experiments
- Amateur radio practice

### Events (Licensed)
- School announcements
- Drive-in movies
- Tour guide systems
- Event broadcasting

### Novelty
- Retro radio restoration
- Fake radio station for display
- Time capsule
- Art installations

## Automation

### Scheduled Broadcasting

```bash
# Crontab
crontab -e

# Play news at 7 AM
0 7 * * * sudo /home/pi/broadcast-news.sh

# Evening music 6-10 PM
0 18 * * * sudo /home/pi/broadcast-music.sh
0 22 * * * killall fm_transmitter
```

### Web Interface

```python
# Simple Flask web control
from flask import Flask, request
import subprocess

app = Flask(__name__)

@app.route('/broadcast')
def broadcast():
    freq = request.args.get('freq', '100.0')
    file = request.args.get('file', 'default.mp3')
    subprocess.Popen(['sudo', './fm_transmitter', '-f', freq, file])
    return f"Broadcasting {file} on {freq} MHz"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

## Playlists

```bash
#!/bin/bash
# playlist.sh

FREQ=100.0
MUSIC_DIR="/home/pi/music"

while true; do
    # Shuffle and play
    find "$MUSIC_DIR" -name "*.mp3" | shuf | while read file; do
        echo "Now playing: $(basename "$file")"
        sudo ./fm_transmitter -f $FREQ "$file"
    done
done
```

## Troubleshooting

**No signal**
- Check antenna connection (GPIO 4)
- Verify frequency not in use
- Increase antenna length
- Check for interference

**Poor quality**
- Use WAV instead of MP3
- Reduce audio bitrate
- Check antenna length
- Try different frequency

**Transmission stops**
- Check power supply
- Monitor CPU usage
- Check for overheating
- Verify file format

**Interference**
- Choose different frequency
- Reduce antenna length
- Check for nearby transmitters

## Alternatives

### USB FM Transmitters
- Legal, type-approved
- Better range control
- More expensive
- Not a fun DIY project!

### Bluetooth/WiFi
- Legal alternatives
- Better quality
- Requires compatible radio
- No fun!

## Technical Details

### How It Works

1. Pi generates square wave on GPIO
2. Square wave at FM frequency
3. Audio modulates the frequency
4. Creates FM signal
5. Antenna radiates signal

### Limitations

- Not pure FM (harmonics)
- Limited audio quality
- Short range
- No stereo separator
- Interference possible

## Safety

- Don't exceed legal power
- Don't interfere with emergency services
- Use appropriate antenna
- Monitor for overheating
- Be a good neighbor

## Legal Frequencies (Examples)

**USA:**
- ISM bands: 902-928 MHz (not FM band)
- Amateur radio: With license
- Part 15 (unlicensed): <0.01W, limited range

**EU:**
- ISM bands: 863-870 MHz
- Amateur radio: With license

**Worldwide:**
- Check local regulations
- Amateur radio requires exam
- Consider WiFi/Bluetooth instead

## Professional Broadcasting

Want to do it legally?
1. Get amateur radio license
2. Use approved equipment
3. Transmit on legal frequencies
4. Follow power limits
5. Identify your station

Or just use:
- Internet radio
- Podcasts
- Streaming services
- Legal and worldwide reach!

## Resources

- [FM_Transmitter GitHub](https://github.com/markondej/fm_transmitter)
- [PiFmRds GitHub](https://github.com/ChristopheJacquet/PiFmRds)
- Local radio regulations
- Amateur radio clubs

## Disclaimer

This project is for **educational purposes only**.
The author and contributors are not responsible for illegal use.
**Always check and follow your local laws and regulations.**

Broadcasting without proper authorization may result in:
- Heavy fines
- Legal action
- Confiscation of equipment
- Criminal charges

**When in doubt, don't transmit!**

Use responsibly and legally! 📻
