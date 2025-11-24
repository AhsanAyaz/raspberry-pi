# 🎬 Media Server

Stream your movies, TV shows, and music with Plex or Jellyfin.

## Options

### Plex (Most Popular)
- ✅ Beautiful interface
- ✅ Great mobile apps
- ✅ Easy remote access
- ✅ Hardware transcoding
- ❌ Some features need Plex Pass

### Jellyfin (Free & Open Source)
- ✅ Completely free
- ✅ No accounts required
- ✅ Open source
- ✅ Privacy-focused
- ❌ Smaller community

### Kodi
- ✅ Excellent for local playback
- ✅ Highly customizable
- ❌ Not a server (client only)

## Hardware Requirements

### Minimum
- Pi 4 (2GB)
- External storage (HDD/SSD)
- Good network (Ethernet recommended)

### Recommended
- Pi 4 (4GB+)
- USB 3.0 SSD or HDD
- Gigabit Ethernet
- Active cooling

## Installation

### Plex

```bash
# Add repository
curl https://downloads.plex.tv/plex-keys/PlexSign.key | sudo apt-key add -
echo "deb https://downloads.plex.tv/repo/deb public main" | sudo tee /etc/apt/sources.list.d/plexmediaserver.list

# Install
sudo apt update
sudo apt install plexmediaserver

# Start
sudo systemctl enable plexmediaserver
sudo systemctl start plexmediaserver
```

Access: `http://raspberrypi.local:32400/web`

### Jellyfin

```bash
# Install
curl https://repo.jellyfin.org/install-debuntu.sh | sudo bash

# Start
sudo systemctl enable jellyfin
sudo systemctl start jellyfin
```

Access: `http://raspberrypi.local:8096`

## Storage Setup

### External Drive

```bash
# Find drive
sudo fdisk -l

# Create mount point
sudo mkdir /media/storage

# Mount drive
sudo mount /dev/sda1 /media/storage

# Auto-mount on boot
echo "/dev/sda1 /media/storage ntfs defaults 0 0" | sudo tee -a /etc/fstab
```

### Network Storage (NAS)

```bash
# Mount NFS
sudo apt install nfs-common
sudo mkdir /media/nas
sudo mount NAS_IP:/share /media/nas

# Auto-mount
echo "NAS_IP:/share /media/nas nfs defaults 0 0" | sudo tee -a /etc/fstab
```

## Media Organization

```
/media/storage/
├── Movies/
│   ├── Avatar (2009)/
│   │   └── Avatar (2009).mkv
│   ├── Inception (2010)/
│   │   └── Inception (2010).mp4
│
├── TV Shows/
│   ├── Breaking Bad/
│   │   ├── Season 01/
│   │   │   ├── S01E01.mkv
│   │   │   ├── S01E02.mkv
│   │   └── Season 02/
│   │       └── S02E01.mkv
│
└── Music/
    ├── Artist Name/
    │   └── Album Name/
    │       ├── 01 Track Name.mp3
    │       └── 02 Track Name.mp3
```

## First Time Setup

### Plex

1. Go to `http://raspberrypi.local:32400/web`
2. Sign in or create account
3. Name your server
4. Add libraries:
   - Movies: `/media/storage/Movies`
   - TV Shows: `/media/storage/TV Shows`
   - Music: `/media/storage/Music`
5. Wait for scan to complete

### Jellyfin

1. Go to `http://raspberrypi.local:8096`
2. Choose language
3. Create admin account
4. Add media libraries
5. Configure metadata providers
6. Done!

## Remote Access

### Plex
- Automatic with Plex account
- Works through Plex relay
- Or manual port forward (32400)

### Jellyfin
- Requires port forwarding (8096)
- Or use reverse proxy
- Or VPN (most secure)

## Transcoding

### Hardware Transcoding (Pi 4)

**Plex:**
- Requires Plex Pass subscription
- Enable in Settings → Transcoder

**Jellyfin:**
- Free! Enable in Dashboard → Playback
- Use OpenMAX or V4L2 codec

### Performance
- Pi 4 can transcode 1080p
- Direct play is better (no transcoding)
- Use compatible formats when possible

## Compatible Formats

### Best for Pi (Direct Play)
- **Video**: H.264 MP4, MKV
- **Audio**: AAC, MP3
- **Subtitles**: SRT (external)

### Will Transcode (Slower)
- HEVC/H.265
- 4K video
- High bitrate files
- Incompatible audio codecs

## Metadata

### Automatic
- Plex/Jellyfin fetch from:
  - TMDb (movies/TV)
  - TVDb (TV shows)
  - MusicBrainz (music)

### Manual
- Edit in web interface
- Add posters
- Fix incorrect matches

## Mobile Apps

### Plex
- iOS/Android apps
- Chromecast support
- Download for offline

### Jellyfin
- Jellyfin app (free)
- Or use web browser
- Chromecast support

## Users & Sharing

### Plex
- Create managed users
- Share library with friends
- Parental controls
- Watch restrictions

### Jellyfin
- Create user accounts
- Per-user permissions
- Library access control

## Subtitle Support

Both support:
- Built-in subtitles
- External SRT files
- Auto-download (with plugins)

### OpenSubtitles Plugin
Auto-download missing subtitles

## DVR (Live TV)

With USB tuner:
- Watch live TV
- Record shows
- Schedule recordings
- EPG (TV guide)

Supported tuners:
- HDHomeRun
- Hauppauge
- Generic USB tuners

## Music Features

- Music library
- Artist bios
- Album art
- Playlists
- Internet radio
- Lyrics
- Sonic analysis

## Collections & Playlists

Group content:
- Movie series (Marvel, Star Wars)
- Custom playlists
- Genre collections
- Smart playlists (auto-updating)

## Plugins & Extensions

### Plex Plugins
- Trakt.tv scrobbling
- Webhooks
- Sub-Zero (subtitles)

### Jellyfin Plugins
- TMDb
- Anime metadata
- Reports
- Playback reporting

## Optimization

### Performance Tips

1. **Use Direct Play**: Avoid transcoding
2. **Optimize files**: Pre-convert to compatible formats
3. **SSD Storage**: Faster than HDD
4. **Wired Network**: Better than WiFi
5. **Cool the Pi**: Prevent throttling

### Pre-Optimization

Convert files for Pi:
```bash
# Install FFmpeg
sudo apt install ffmpeg

# Convert to Pi-friendly format
ffmpeg -i input.mkv -c:v h264_omx -c:a aac output.mp4
```

## Backup

Important files:
- `/var/lib/plexmediaserver/` (Plex)
- `/var/lib/jellyfin/` (Jellyfin)
- Media files (obviously!)

```bash
# Backup Plex database
sudo service plexmediaserver stop
tar -czf plex-backup.tar.gz /var/lib/plexmediaserver/
sudo service plexmediaserver start
```

## Security

- Don't expose directly to internet
- Use strong passwords
- Enable 2FA (Plex)
- Regular updates
- Limit user permissions
- Use VPN for remote access

## Alternatives

### Emby
- Similar to Plex/Jellyfin
- Paid premium features
- Good performance

### OSMC/LibreELEC
- Kodi-based
- Great for local playback
- Less server-oriented

### Navidrome
- Music only
- Subsonic API
- Lightweight

## Troubleshooting

**Slow streaming**
- Check network speed
- Reduce quality
- Avoid transcoding
- Check CPU usage

**Metadata not loading**
- Check file naming
- Refresh metadata
- Check internet connection
- Verify folder permissions

**Can't access remotely**
- Check port forwarding
- Verify firewall
- Check dynamic DNS
- Try VPN

**Transcoding fails**
- Enable hardware acceleration
- Reduce quality
- Check codec support
- Update software

## Power Consumption

- Pi 4: ~8W
- With HDD: ~12W
- Cost: $10-15/year

Compare to:
- Always-on PC: ~100W = $100/year
- Savings: $85/year!

## Legal Considerations

⚠️ **Important:**
- Only stream content you own
- Respect copyright laws
- Don't share copyrighted content
- Personal use only

## Cost Estimate

### Hardware
- Pi 4 (4GB): $75
- Case with fan: $15
- 2TB USB HDD: $60
- Power supply: Included
- **Total: ~$150**

### Software
- Plex: Free (Plex Pass: $5/mo)
- Jellyfin: Free
- No subscriptions!

Compare to streaming services:
- Netflix: $15/month = $180/year
- Disney+: $10/month = $120/year
- HBO Max: $15/month = $180/year
- **Total: ~$480/year**

## Use Cases

- Cut cable TV
- Personal movie collection
- Family media sharing
- Vacation home entertainment
- Offline media access
- Music streaming
- Photo library
- Home videos

## Resources

- [Plex](https://www.plex.tv/)
- [Jellyfin](https://jellyfin.org/)
- [r/PleX](https://reddit.com/r/plex)
- [r/Jellyfin](https://reddit.com/r/jellyfin)
