# 🔐 VPN Server

Create your own VPN server for secure remote access to home network.

## Why Run Your Own VPN?

- **Privacy**: No third-party logging
- **Security**: Encrypted connection
- **Access**: Reach home devices remotely
- **Save Money**: No VPN subscription
- **Trust**: You control everything
- **Ad-blocking**: Access Pi-hole remotely

## VPN Options

### 1. WireGuard (Recommended)
- ✅ Modern, fast
- ✅ Easy setup
- ✅ Great performance
- ✅ Mobile apps
- ✅ Best choice for most users

### 2. OpenVPN
- ✅ Mature, stable
- ✅ Works everywhere
- ✅ Well documented
- ❌ Slower than WireGuard
- ❌ More complex

### 3. Tailscale (Easiest)
- ✅ Zero configuration
- ✅ Works behind NAT
- ✅ Mesh network
- ✅ Free for personal use
- ❌ Uses third-party coordination

## Installation

### WireGuard with PiVPN

```bash
# One-line install
curl -L https://install.pivpn.io | bash

# Follow prompts:
# 1. Static IP warning - note it
# 2. Choose WireGuard
# 3. Default port 51820 (or custom)
# 4. DNS: Pi-hole or Google
# 5. Public IP or dynamic DNS
# 6. Unattended upgrades: Yes
```

### Manual WireGuard

```bash
# Install
sudo apt update
sudo apt install wireguard

# Generate keys
wg genkey | tee privatekey | wg pubkey > publickey

# Configure
sudo nano /etc/wireguard/wg0.conf
```

Configuration:
```ini
[Interface]
Address = 10.8.0.1/24
ListenPort = 51820
PrivateKey = SERVER_PRIVATE_KEY

# Enable IP forwarding
PostUp = sysctl -w net.ipv4.ip_forward=1
PostUp = iptables -A FORWARD -i wg0 -j ACCEPT
PostUp = iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
PostDown = iptables -D FORWARD -i wg0 -j ACCEPT
PostDown = iptables -t nat -D POSTROUTING -o eth0 -j MASQUERADE

[Peer]
# Client 1
PublicKey = CLIENT_PUBLIC_KEY
AllowedIPs = 10.8.0.2/32
```

Start WireGuard:
```bash
sudo systemctl enable wg-quick@wg0
sudo systemctl start wg-quick@wg0
```

## Add VPN Clients

### Using PiVPN

```bash
# Add new client
pivpn add

# Enter name (e.g., "phone")
# QR code shown for mobile devices
# Config file saved for computers
```

### Manual Client Config

```ini
[Interface]
PrivateKey = CLIENT_PRIVATE_KEY
Address = 10.8.0.2/24
DNS = 10.8.0.1

[Peer]
PublicKey = SERVER_PUBLIC_KEY
Endpoint = YOUR_PUBLIC_IP:51820
AllowedIPs = 0.0.0.0/0, ::/0  # Route all traffic
PersistentKeepalive = 25
```

## Port Forwarding

Forward port 51820 (WireGuard) on your router:

1. Access router admin
2. Find Port Forwarding section
3. Add rule:
   - External Port: 51820
   - Internal IP: Pi's IP
   - Internal Port: 51820
   - Protocol: UDP
4. Save

## Dynamic DNS

If you don't have static IP:

### DuckDNS (Free)

```bash
# Sign up at duckdns.org
# Create subdomain: yourname.duckdns.org

# Install updater
mkdir ~/duckdns
cd ~/duckdns
nano duck.sh
```

Add to duck.sh:
```bash
echo url="https://www.duckdns.org/update?domains=yourname&token=YOUR_TOKEN&ip=" | curl -k -o ~/duckdns/duck.log -K -
```

```bash
chmod +x duck.sh

# Test
./duck.sh

# Add to crontab
crontab -e
# Add line:
*/5 * * * * ~/duckdns/duck.sh >/dev/null 2>&1
```

## Client Setup

### iOS/Android
1. Install WireGuard app
2. Scan QR code (from pivpn)
3. Enable connection

### Windows
1. Download WireGuard from wireguard.com
2. Import config file
3. Activate

### Linux/Mac
```bash
# Install WireGuard
# Copy config to /etc/wireguard/wg0.conf
sudo wg-quick up wg0
```

## Usage

Once connected:
- All traffic encrypted
- Appears to come from home IP
- Access home devices
- Use Pi-hole for ad blocking
- Bypass geo-restrictions

## Testing VPN

```bash
# Check if running
sudo wg show

# View connected clients
pivpn -c

# Check bandwidth
pivpn -b
```

From client:
- Check IP: https://whatismyipaddress.com/
- Should show home IP
- Test accessing local devices

## Performance

### WireGuard
- Low CPU usage
- High throughput
- Low latency
- Battery friendly

### Expected Speeds
- Pi 4: 100+ Mbps
- Pi 3B+: 40-50 Mbps
- Pi Zero: 10-15 Mbps

Limited by:
- Home upload speed
- Pi's processing
- Network conditions

## Security

### Best Practices
- Use strong keys (done automatically)
- Change default port (optional)
- Keep Pi updated
- Monitor connections
- Disable when not needed
- Use unique configs per device

### Firewall

```bash
# Install UFW
sudo apt install ufw

# Allow SSH
sudo ufw allow 22/tcp

# Allow WireGuard
sudo ufw allow 51820/udp

# Enable
sudo ufw enable
```

## Split Tunneling

Route only home traffic through VPN:

```ini
# In client config, change:
AllowedIPs = 192.168.1.0/24, 10.8.0.0/24

# Instead of:
AllowedIPs = 0.0.0.0/0
```

Benefits:
- Faster browsing
- Lower latency
- Save bandwidth
- Access both local and home network

## Troubleshooting

**Can't connect**
- Check port forwarding
- Verify public IP/DynDNS
- Check firewall
- Verify WireGuard running

**Connected but no internet**
- Check IP forwarding enabled
- Verify iptables rules
- Check DNS settings

**Slow speeds**
- Normal - limited by upload
- Check home internet speed
- Try split tunneling
- Check CPU usage on Pi

**Connection drops**
- Add PersistentKeepalive = 25
- Check router stability
- Verify power to Pi

## Management

### List Clients
```bash
pivpn -l
```

### Remove Client
```bash
pivpn -r
```

### Show QR Code Again
```bash
pivpn -qr client_name
```

### Backup Configs
```bash
# Copy /etc/wireguard/ to safe location
cp -r /etc/wireguard ~/wireguard-backup
```

## Advanced Features

### Kill Switch

Automatically disconnect if VPN drops:
```ini
# Add to client config
PostUp = iptables -I OUTPUT ! -o %i -m mark ! --mark $(wg show %i fwmark) -m addrtype ! --dst-type LOCAL -j REJECT
PreDown = iptables -D OUTPUT ! -o %i -m mark ! --mark $(wg show %i fwmark) -m addrtype ! --dst-type LOCAL -j REJECT
```

### Multiple VPN Servers

Create separate configs:
```bash
wg-quick up wg1  # Second VPN
```

### Site-to-Site VPN

Connect two locations:
- Office ↔ Home
- Two homes
- Share resources

## Monitoring

### Check Status
```bash
sudo wg show
```

### Monitor Traffic
```bash
watch -n 1 sudo wg show
```

### Log Connections
```bash
# View logs
sudo journalctl -u wg-quick@wg0 -f
```

## IPv6 Support

```ini
# Add to interface
Address = 10.8.0.1/24, fd42:42:42::1/64

# Add to AllowedIPs
AllowedIPs = 0.0.0.0/0, ::/0
```

## Alternative: Tailscale

Easiest option:

```bash
# Install
curl -fsSL https://tailscale.com/install.sh | sh

# Authenticate
sudo tailscale up

# Done!
```

Benefits:
- Zero configuration
- Works behind NAT
- Mesh network
- Access from anywhere
- Free for personal use

## Use Cases

### Personal
- Secure public WiFi
- Access home network
- Stream media remotely
- Remote desktop
- File access

### Work
- Work from anywhere securely
- Access development servers
- Test websites
- Remote administration

### Privacy
- Hide IP address
- Encrypted browsing
- Use home Pi-hole remotely
- Bypass censorship

## Cost Comparison

### DIY VPN
- Pi: $35-75 (one-time)
- Power: $1-9/year
- **Total: ~$36-84 first year, then $1-9/year**

### Commercial VPN
- NordVPN: $60-140/year
- ExpressVPN: $100/year
- Typical: $60-100/year

### Savings
- $60/year × 5 years = $300
- Pi pays for itself quickly!

## Limitations

### DIY VPN
- ❌ Single server location (your home)
- ❌ Limited by home upload speed
- ❌ You maintain it
- ❌ Single point of failure

### Commercial VPN
- ✅ Multiple locations
- ✅ High speeds
- ✅ Professional support
- ✅ High reliability

### Best of Both
- DIY VPN for home access
- Commercial VPN for privacy/speed

## Legal Considerations

- Legal to run VPN
- Don't use for illegal activities
- Check ToS with ISP
- May violate streaming service ToS
- Be responsible

## Resources

- [PiVPN](https://pivpn.io/)
- [WireGuard](https://www.wireguard.com/)
- [Tailscale](https://tailscale.com/)
- [DuckDNS](https://www.duckdns.org/)
