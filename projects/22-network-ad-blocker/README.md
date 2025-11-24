# 🚫 Network Ad Blocker (Pi-hole)

Block ads and trackers network-wide - no software on each device!

## Overview

Set up your Raspberry Pi as a DNS-level ad blocker. All devices on your network get ad-free browsing automatically.

## Features

- **Network-wide blocking**: All devices protected
- **No client software**: Works on any device
- **Faster browsing**: Blocked ads don't load
- **Privacy**: Block trackers and telemetry
- **Bandwidth savings**: Don't download ads
- **Customizable**: Whitelist/blacklist
- **Statistics**: See what's being blocked
- **Web interface**: Easy management

## Installation

### Method 1: Pi-hole (Recommended)

```bash
curl -sSL https://install.pi-hole.net | bash
```

Follow the installer prompts:
1. Choose network interface
2. Select upstream DNS (Google, Cloudflare, etc.)
3. Install web interface
4. Choose blocklists
5. Set admin password

### Method 2: AdGuard Home

```bash
wget https://static.adguard.com/adguardhome/release/AdGuardHome_linux_armv7.tar.gz
tar xvf AdGuardHome_linux_armv7.tar.gz
cd AdGuardHome
sudo ./AdGuardHome -s install
```

## Configuration

### Set Pi as DNS Server

**Router Method (Recommended):**
1. Access router admin (usually 192.168.1.1)
2. Find DHCP/DNS settings
3. Set Pi's IP as primary DNS
4. Save and reboot router

**Per-Device Method:**
1. Go to device network settings
2. Set DNS manually
3. Primary DNS: Pi's IP (e.g., 192.168.1.100)
4. Secondary DNS: 8.8.8.8 (backup)

### Static IP for Pi

```bash
# Edit dhcpcd.conf
sudo nano /etc/dhcpcd.conf

# Add at end:
interface eth0
static ip_address=192.168.1.100/24
static routers=192.168.1.1
static domain_name_servers=1.1.1.1 8.8.8.8
```

## Web Interface

Access Pi-hole admin:
`http://pi.hole/admin` or `http://192.168.1.100/admin`

Features:
- Dashboard with statistics
- Query log (see all DNS requests)
- Whitelist/blacklist management
- Blocklist management
- Tools and diagnostics
- Settings configuration

## Blocklists

Default lists block:
- Advertising domains
- Tracking domains
- Malware domains
- Telemetry domains

### Additional Blocklists

Add more lists in Settings → Blocklists:

```
# More aggressive blocking
https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts

# Suspicious domains
https://raw.githubusercontent.com/PolishFiltersTeam/KADhosts/master/KADhosts.txt

# Facebook trackers
https://raw.githubusercontent.com/jmdugan/blocklists/master/corporations/facebook/all

# Cryptomining
https://raw.githubusercontent.com/Rpsl/cryptomining-hosts/master/hosts
```

### Regex Blocking

Block patterns:
```regex
^ad[sxv]?[0-9]*\.
^analytics\.
^banner\.
^telemetry\.
```

## Whitelist

Some sites break without ads. Whitelist them:

```bash
# Via command line
pihole -w google-analytics.com

# Or use web interface
```

Common whitelists:
- Payment processors
- Some news sites
- CDNs
- Authentication domains

## Statistics

View:
- Total queries
- Blocked percentage
- Top blocked domains
- Top clients
- Query types
- Upstream servers

## DNS Over HTTPS (DoH)

Encrypt DNS queries:

```bash
# Install cloudflared
wget https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-arm
sudo mv cloudflared-linux-arm /usr/local/bin/cloudflared
sudo chmod +x /usr/local/bin/cloudflared

# Configure
sudo cloudflared service install
```

Update Pi-hole to use DoH:
- Settings → DNS
- Uncheck upstream DNS
- Custom: `127.0.0.1#5053`

## Advanced Features

### Local DNS Records

Add custom domains:
```bash
# Edit /etc/pihole/custom.list
192.168.1.50 homeserver.local
192.168.1.51 nas.local
```

### DHCP Server

Replace router's DHCP:
- Settings → DHCP
- Enable DHCP server
- Set range (e.g., 192.168.1.100-192.168.1.200)
- Disable router's DHCP

### Conditional Forwarding

For local hostnames:
- Settings → DNS → Conditional Forwarding
- Enable
- Router IP: 192.168.1.1
- Local domain: home

## Performance

- **RAM Usage**: ~150MB
- **CPU Usage**: Minimal
- **Storage**: Logs can grow (configure rotation)
- **Network**: No noticeable impact

## Backup & Restore

```bash
# Backup
pihole -a teleporter

# Restore
# Upload backup file in web interface
```

## Update

```bash
pihole -up
```

## Monitoring

### Check Status
```bash
pihole status
```

### View Live Queries
```bash
pihole -t
```

### Statistics
```bash
pihole -c
```

## Mobile Access

Access from anywhere:
1. Set up VPN (see Project 23)
2. Or use Tailscale for easy setup
3. Connect to VPN
4. Access Pi-hole as normal

## Comparison: Pi-hole vs AdGuard Home

### Pi-hole
- ✅ Mature, stable
- ✅ Large community
- ✅ Great documentation
- ✅ Lightweight
- ❌ Basic web interface

### AdGuard Home
- ✅ Modern UI
- ✅ More features out of box
- ✅ Per-client settings
- ✅ Easier DoH/DoT setup
- ❌ Newer, smaller community

## What Gets Blocked

### Ads
- Banner ads
- Video ads (YouTube, etc.)
- Pop-ups
- Ad injections

### Tracking
- Google Analytics
- Facebook Pixel
- Tracking cookies
- Fingerprinting

### Malware
- Known malware domains
- Phishing sites
- Suspicious domains

### Telemetry
- Windows telemetry
- Amazon device tracking
- Smart TV tracking
- App analytics

## What Doesn't Get Blocked

### First-party ads
- Amazon product listings
- Google Shopping
- Facebook feed ads
- YouTube video ads (built-in)

### Workarounds
- Sites using same domain for content and ads
- Encrypted ad delivery
- IP-based ads

For these, use browser extensions:
- uBlock Origin
- Privacy Badger

## Troubleshooting

**Sites not loading**
- Check whitelist
- Temporarily disable Pi-hole
- Check DNS settings

**Slow browsing**
- Check upstream DNS servers
- Try different DNS (1.1.1.1, 8.8.8.8)
- Check network connection

**Some devices not protected**
- Verify DNS settings
- Some devices have hardcoded DNS
- Check router DHCP settings

**Pi-hole not blocking**
- Update blocklists (Tools → Update Gravity)
- Check DNS is pointing to Pi
- Verify Pi-hole is running: `pihole status`

## Best Practices

### Set Static IP
Prevent Pi's IP from changing

### Update Blocklists
Weekly or monthly updates

### Monitor Logs
Check for false positives

### Backup Configuration
Regular backups before changes

### Redundancy
Secondary Pi-hole or fallback DNS

## Power Consumption

Pi Zero W: ~1W = $1.50/year
Pi 4: ~6W = $9/year

Compare to:
- Ad blocker subscriptions: $30-50/year
- Multiple devices protected
- Better privacy

## Legal & Ethical

- Legal to block ads
- Your network, your rules
- Some sites request whitelist
- Consider supporting content creators

## Family-Friendly Filtering

Block adult content:
```bash
# Add blocklists
https://raw.githubusercontent.com/StevenBlack/hosts/master/alternates/porn/hosts
```

## Use Cases

- Home network protection
- Office/small business
- Guest WiFi with ad blocking
- Kids' devices
- IoT device privacy
- Public space WiFi
- Educational networks

## Integration

### Home Assistant
```yaml
sensor:
  - platform: pi_hole
    host: 192.168.1.100
    monitored_conditions:
      - ads_blocked_today
      - ads_percentage_today
```

### Grafana Dashboard
Beautiful statistics dashboard

### IFTTT
Triggers based on blocked domains

## Alternative Uses

- Parental controls
- Malware protection
- Network monitoring
- DNS caching
- Local DNS server
- Development testing

## ROI (Return on Investment)

**Costs:**
- Pi Zero W: $10
- Power: $1.50/year

**Benefits:**
- Faster browsing
- Less bandwidth
- Better privacy
- No ads on all devices
- Protection for guests

**Priceless!**

## Resources

- [Pi-hole](https://pi-hole.net/)
- [AdGuard Home](https://adguard.com/en/adguard-home/overview.html)
- [Firebog Blocklists](https://firebog.net/)
- [r/pihole](https://reddit.com/r/pihole)
