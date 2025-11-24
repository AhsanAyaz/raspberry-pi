# 🎮 Retro Gaming Console

Turn your Pi into a retro gaming console with RetroPie!

## What is RetroPie?

Emulation platform for classic games:
- NES, SNES, Sega Genesis
- PlayStation, N64
- Arcade games
- Game Boy, GBA
- And 50+ more systems!

## Legal Note

⚠️ **Important:**
- Only use ROMs you own
- Downloading ROMs you don't own is piracy
- BIOS files must be from your own consoles
- Respect copyright laws

## Installation

### Method 1: Pre-built Image (Easiest)

1. Download RetroPie image from [retropie.org.uk](https://retropie.org.uk/download/)
2. Flash to SD card using Raspberry Pi Imager
3. Boot Pi
4. Done!

### Method 2: Manual Install

```bash
# On existing Raspberry Pi OS
sudo apt update
sudo apt install git lsb-release
git clone --depth=1 https://github.com/RetroPie/RetroPie-Setup.git
cd RetroPie-Setup
sudo ./retropie_setup.sh
# Choose "Basic Install"
```

## Hardware Setup

### Controllers

**Recommended:**
- Xbox One/Series controller (USB or Bluetooth)
- PlayStation 4/5 controller (Bluetooth)
- 8BitDo controllers (retro style)
- USB arcade stick

**Budget:**
- Generic USB controllers ($10-15)
- Works fine for most games

### Display
- HDMI TV/monitor
- Supports up to 1080p
- CRT for authentic experience

### Optional Accessories
- Arcade stick
- Light gun (for compatible games)
- Arcade cabinet build
- Handheld case (Pi Zero)

## First Time Setup

1. **Boot RetroPie**
2. **Configure controller**: Press and hold any button
3. **Map buttons**: Follow on-screen prompts
4. **Setup WiFi**: RetroPie menu → WiFi
5. **Enable SSH**: RetroPie menu → Raspi-Config

## Adding Games (ROMs)

### Via USB Drive

1. Format USB drive as FAT32
2. Create folder named `retropie`
3. Plug into Pi, wait 30 seconds
4. Unplug USB, plug into computer
5. Copy ROMs to `retropie/roms/[system]/`
6. Plug USB back into Pi
7. Restart EmulationStation

### Via Network (Samba)

```
# Windows: Explorer address bar
\\retropie\roms\

# Mac: Finder → Go → Connect to Server
smb://retropie/roms/

# Copy ROMs to appropriate folders
```

### Via SCP/SFTP

```bash
scp game.nes pi@retropie:~/RetroPie/roms/nes/
```

## ROM Organization

```
~/RetroPie/roms/
├── nes/          # Nintendo Entertainment System
├── snes/         # Super Nintendo
├── genesis/      # Sega Genesis/Mega Drive
├── n64/          # Nintendo 64
├── psx/          # PlayStation
├── arcade/       # MAME/FinalBurn Neo
├── gb/           # Game Boy
├── gba/          # Game Boy Advance
└── ...
```

## BIOS Files

Some systems require BIOS:

### PlayStation
- `scph5501.bin` (US)
- `scph5502.bin` (EU)
- `scph5500.bin` (Japan)

Place in: `~/RetroPie/BIOS/`

### Sega CD
- `bios_CD_U.bin` (US)
- `bios_CD_E.bin` (EU)
- `bios_CD_J.bin` (Japan)

### Arcade (MAME)
- Various BIOS sets
- ROM set must match MAME version

## Emulators

### Supported Systems

**Nintendo:**
- NES (Famicom)
- SNES (Super Famicom)
- N64
- Game Boy / GBC / GBA
- GameCube (limited)

**Sega:**
- Master System
- Genesis (Mega Drive)
- Sega CD
- 32X
- Dreamcast (Pi 4 only, limited)

**Sony:**
- PlayStation 1
- PSP (Pi 4, some games)

**Arcade:**
- MAME
- FinalBurn Neo
- Neo Geo

**Others:**
- Atari 2600
- Commodore 64
- DOS games
- ScummVM

### Performance

**Pi 4:**
- Perfect: NES, SNES, Genesis, GB/GBA
- Great: PS1, N64, Arcade
- Good: PSP, Dreamcast (some games)

**Pi 3:**
- Perfect: NES, SNES, Genesis, GB/GBA
- Good: PS1, some N64
- Slow: PSP, Dreamcast

**Pi Zero:**
- Good: NES, GB, some SNES
- Slow: PS1, N64

## Configuration

### Graphics Settings

Access during game: Select + X

- **Shaders**: CRT effects, scanlines
- **Resolution**: Change output resolution
- **Aspect ratio**: 4:3, 16:9, original
- **Filters**: Smoothing, interpolation

### Retroarch Configuration

`/opt/retropie/configs/all/retroarch.cfg`

Common tweaks:
```ini
# Rewind (go back in time)
rewind_enable = true

# Save states on exit
savestate_auto_save = true
savestate_auto_load = true

# Screenshots
screenshot_directory = ~/RetroPie/screenshots
```

### Per-Game Settings

Access RetroArch menu: Select + X
- Quick Menu → Save Game Options

## Scraping

Add game artwork automatically:

1. Start Menu → Scraper
2. Choose source (ScreenScraper recommended)
3. Select systems
4. Start scraping
5. Wait (can take a while)

Result: Box art, descriptions, ratings

## Themes

Change EmulationStation appearance:

```bash
# Access theme downloader
RetroPie menu → ES Themes

# Popular themes:
# - Carbon (default)
# - Art Book
# - Pixel
# - Comic Book
```

## Save States

Quick save/load:
- **Save**: Select + Right Shoulder
- **Load**: Select + Left Shoulder
- **Change slot**: Select + D-pad Up/Down

## Cheats

1. Enable in RetroArch settings
2. Download cheat files
3. Access: Select + X → Cheats

## Arcade Setup (MAME)

More complex due to ROM sets:

1. **Choose ROM set version**
   - MAME 2003 (0.78) - recommended for Pi 3/4
   - FinalBurn Neo - good alternative

2. **Download matching ROM set**
   - Must match emulator version!
   - Full ROM set: 30-40 GB

3. **Copy ROMs to** `~/RetroPie/roms/arcade/`

4. **Select emulator per game**
   - Some games work better in different emulators

## Custom Controls

### Per-Game
```bash
cd /opt/retropie/configs/[system]/
nano retroarch.cfg
```

### Keyboard Shortcuts

Default:
- Start: Enter
- Select: Right Shift
- A: X
- B: Z

## Kodi Integration

Add media center:

```bash
sudo ~/RetroPie-Setup/retropie_setup.sh
# Manage Packages → Opt → Kodi → Install

# Access from EmulationStation → Ports → Kodi
```

## Bluetooth Controllers

Pair controller:

1. RetroPie menu → Bluetooth
2. Register new device
3. Put controller in pair mode
4. Select controller
5. Configure buttons

## Performance Optimization

### Overclock (Pi 3/4)

```bash
sudo nano /boot/config.txt

# Add for Pi 4:
over_voltage=6
arm_freq=2000

# Reboot
sudo reboot
```

⚠️ Use good cooling!

### Reduce Resolution

For demanding games:
- Start game
- Select + X
- Settings → Video → Resolution

## Building an Arcade Cabinet

DIY arcade machine:

**Parts:**
- Pi 4
- Monitor (LCD)
- Arcade controls (joystick, buttons)
- Amplifier + speakers
- Wood for cabinet

**Cost: ~$200-500**

### Arcade Control Boards
- USB encoder board ($20-40)
- Connects arcade buttons to Pi
- Pre-configured for MAME

## Portable Handheld

Use Pi Zero:

**Options:**
- **Freeplay Zero**: DIY kit
- **GameBoy case mods**: Custom builds
- **Commercial**: Retroflag GPi Case

## Best Games by System

### NES
- Super Mario Bros 3
- The Legend of Zelda
- Mega Man 2

### SNES
- Super Mario World
- The Legend of Zelda: A Link to the Past
- Super Metroid

### Genesis
- Sonic the Hedgehog 2
- Streets of Rage 2
- Gunstar Heroes

### N64
- Super Mario 64
- The Legend of Zelda: Ocarina of Time
- GoldenEye 007

### PS1
- Final Fantasy VII
- Metal Gear Solid
- Crash Bandicoot

## Multiplayer

Support for multiple controllers:
- Up to 4 players (most systems)
- Local co-op
- Versus mode
- Party games

## Updates

```bash
sudo ~/RetroPie-Setup/retropie_setup.sh
# Choose "Update"
```

## Backup

Important files:
- ROMs: `~/RetroPie/roms/`
- Saves: `~/RetroPie/saves/`
- Config: `/opt/retropie/configs/`

```bash
# Backup
tar -czf retropie-backup.tar.gz ~/RetroPie

# Restore
tar -xzf retropie-backup.tar.gz -C ~/
```

## Troubleshooting

**Black screen**
- Check HDMI cable
- Try safe mode HDMI
- Check power supply (5V 3A)

**No sound**
- Check audio settings
- HDMI vs headphone jack
- Increase volume (Select + Right)

**Controller not working**
- Re-configure in EmulationStation
- Check USB connection
- Try different port

**Game won't load**
- Check ROM compatibility
- Verify BIOS files
- Try different emulator

## Resources

- [RetroPie Docs](https://retropie.org.uk/docs/)
- [r/RetroPie](https://reddit.com/r/retropie)
- [RetroPie Forum](https://retropie.org.uk/forum/)
- [Arcade Database](https://adb.arcadeitalia.net/)

## Alternatives

- **Recalbox**: Similar, easier setup
- **Lakka**: Lightweight
- **Batocera**: Modern interface
- **EmuELEC**: Powerful for Pi 4

## Fun Fact

RetroPie can play games from 1977-2005!
That's almost 30 years of gaming history!

Enjoy your retro gaming! 🕹️
