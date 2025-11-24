# 💾 Network Attached Storage (NAS)

Build your own personal cloud storage server.

## Overview

Create a NAS to:
- Store files centrally
- Access from any device
- Automatic backups
- Replace Dropbox/Google Drive
- Save on subscriptions

## Software Options

### OpenMediaVault (Recommended)
- ✅ Web-based GUI
- ✅ Easy setup
- ✅ Plugin system
- ✅ SMB, NFS, FTP support

### Samba (Simple)
- ✅ Just file sharing
- ✅ Lightweight
- ✅ Works with everything

### Nextcloud (Cloud Features)
- ✅ Like Dropbox
- ✅ Calendar, contacts
- ✅ Mobile apps
- ✅ Document editing

## Installation

### OpenMediaVault

```bash
# Download script
wget -O - https://github.com/OpenMediaVault-Plugin-Developers/installScript/raw/master/install | sudo bash

# Wait 15-20 minutes for installation
# Pi will reboot automatically
```

Access: `http://raspberrypi.local`
- Default user: `admin`
- Default password: `openmediavault`

### Samba Only

```bash
# Install Samba
sudo apt update
sudo apt install samba samba-common-bin

# Create share directory
sudo mkdir /media/share
sudo chmod 777 /media/share

# Configure Samba
sudo nano /etc/samba/smb.conf
```

Add to smb.conf:
```ini
[Share]
path = /media/share
writeable = yes
create mask = 0777
directory mask = 0777
public = yes
```

Restart:
```bash
sudo systemctl restart smbd
```

### Nextcloud

```bash
# Install dependencies
sudo apt install apache2 php php-mysql mariadb-server php-xml php-mbstring php-gd php-curl php-zip

# Download Nextcloud
cd /var/www/html
sudo wget https://download.nextcloud.com/server/releases/latest.tar.bz2
sudo tar -xjf latest.tar.bz2
sudo chown -R www-data:www-data nextcloud
```

Access: `http://raspberrypi.local/nextcloud`

## Storage Setup

### Single External Drive

```bash
# Find drive
sudo fdisk -l

# Format (if new)
sudo mkfs.ext4 /dev/sda1

# Mount
sudo mkdir /media/nas
sudo mount /dev/sda1 /media/nas

# Auto-mount
echo "/dev/sda1 /media/nas ext4 defaults 0 0" | sudo tee -a /etc/fstab

# Set permissions
sudo chmod 777 /media/nas
```

### Multiple Drives (RAID)

**RAID 1 (Mirror):** 2 drives, 50% capacity, redundancy
```bash
sudo apt install mdadm
sudo mdadm --create /dev/md0 --level=1 --raid-devices=2 /dev/sda1 /dev/sdb1
```

**RAID 0 (Stripe):** 2+ drives, 100% capacity, no redundancy
```bash
sudo mdadm --create /dev/md0 --level=0 --raid-devices=2 /dev/sda1 /dev/sdb1
```

## Access Methods

### SMB/CIFS (Windows/Mac/Linux)

**Windows:**
- File Explorer
- `\\raspberrypi\Share`
- Enter credentials

**Mac:**
- Finder → Go → Connect to Server
- `smb://raspberrypi/Share`

**Linux:**
```bash
sudo apt install cifs-utils
sudo mount -t cifs //raspberrypi/Share /mnt/nas -o user=pi
```

### NFS (Linux/Mac)

Setup NFS server:
```bash
sudo apt install nfs-kernel-server
echo "/media/nas *(rw,sync,no_subtree_check)" | sudo tee -a /etc/exports
sudo exportfs -a
```

Client mount:
```bash
sudo mount raspberrypi:/media/nas /mnt/nas
```

### FTP

```bash
sudo apt install vsftpd
sudo nano /etc/vsftpd.conf
```

Enable:
```
write_enable=YES
local_umask=022
```

### WebDAV

Access via web browser!
```bash
sudo apt install apache2
sudo a2enmod dav dav_fs
```

## Users & Permissions

### Samba Users

```bash
# Add user
sudo adduser alice
sudo smbpasswd -a alice

# Set folder permissions
sudo chown alice:alice /media/nas/alice
sudo chmod 750 /media/nas/alice
```

### OpenMediaVault Users

- Access Control → User
- Add users
- Set permissions per share

## Backup Strategies

### Time Machine (Mac)

```bash
# Install Netatalk
sudo apt install netatalk

# Configure for Time Machine
sudo nano /etc/netatalk/afp.conf
```

Add:
```ini
[Time Machine]
path = /media/nas/timemachine
time machine = yes
```

### rsync Backups

```bash
# Backup from PC to NAS
rsync -av /home/user/Documents/ pi@raspberrypi:/media/nas/backup/

# Schedule with cron
crontab -e
# Add: 0 2 * * * rsync -av /home/user/Documents/ pi@raspberrypi:/media/nas/backup/
```

### Automated Backups

```python
# backup.py
import os
import datetime

backup_dir = f"/media/nas/backup-{datetime.date.today()}"
source = "/home/user/Documents"
os.system(f"rsync -av {source} {backup_dir}")
```

## Remote Access

### VPN (Recommended)
Use Project 23 VPN server

### Port Forwarding
- ⚠️ Less secure
- Forward ports 445 (SMB), 2049 (NFS), 21 (FTP)
- Use strong passwords

### Nextcloud
Built-in remote access

## Security

### Secure Samba

```ini
# In smb.conf
[global]
restrict anonymous = 2
invalid users = root
hosts allow = 192.168.1.0/24
hosts deny = 0.0.0.0/0
```

### Firewall

```bash
sudo apt install ufw
sudo ufw allow from 192.168.1.0/24 to any port 445
sudo ufw enable
```

### Encryption

Encrypt sensitive data:
```bash
# Install LUKS
sudo apt install cryptsetup

# Encrypt drive
sudo cryptsetup luksFormat /dev/sda1
sudo cryptsetup open /dev/sda1 encrypted_drive
sudo mkfs.ext4 /dev/mapper/encrypted_drive
```

## Performance Optimization

### Use USB 3.0
Much faster than USB 2.0

### Use SSD
- Faster than HDD
- Silent
- Less heat
- More expensive

### Network
- Gigabit Ethernet
- Good quality cables
- Direct connection to router

### Disable Unnecessary Services
```bash
sudo systemctl disable bluetooth
sudo systemctl disable avahi-daemon
```

## Monitoring

### Disk Health

```bash
# Install smartmontools
sudo apt install smartmontools

# Check disk health
sudo smartctl -a /dev/sda

# Temperature
sudo hddtemp /dev/sda
```

### Space Usage

```bash
# Check free space
df -h

# Find large files
du -h /media/nas | sort -rh | head -20
```

### Network Speed

```bash
# Install iperf3
sudo apt install iperf3

# Server mode on Pi
iperf3 -s

# Client mode on PC
iperf3 -c raspberrypi
```

## Media Scanning

Disable indexing for performance:
```bash
# Disable locate database
sudo systemctl disable mlocate.timer

# Disable thumbnail generation
# In file manager preferences
```

## Power Management

### Drive Spin Down

```bash
# Install hdparm
sudo apt install hdparm

# Spin down after 10 minutes
sudo hdparm -S 120 /dev/sda

# Make permanent
echo "/dev/sda {spindown_time = 120}" | sudo tee /etc/hdparm.conf
```

### Scheduled Shutdown

```bash
# Cron job to shutdown at night
crontab -e
# Add: 0 23 * * * sudo shutdown -h now
```

## Maintenance

### Regular Tasks

- Check disk health monthly
- Test backups regularly
- Update software
- Monitor disk space
- Clean up old files

### Disk Check

```bash
# Check filesystem
sudo umount /media/nas
sudo fsck /dev/sda1
sudo mount /media/nas
```

## Common Issues

**Slow transfer speeds**
- Use wired connection
- Check USB 3.0 ports
- Disable power management
- Update firmware

**Permission denied**
- Check user permissions
- Verify mount options
- Check SELinux/AppArmor

**Drive not mounting**
- Check /etc/fstab
- Verify power supply
- Check USB cable
- Try different port

## Capacity Planning

### Storage Needs
- Documents: 1-10 GB
- Photos: 50-500 GB
- Videos: 500 GB - 4 TB
- Backups: Same as source
- Media library: 1-10+ TB

### Drive Options
- 1TB: $40-50
- 2TB: $60-70
- 4TB: $90-110
- 8TB: $150-200

## Cost Comparison

### DIY NAS
- Pi 4: $75
- 2TB HDD: $60
- Case: $15
- Power: $10/year
- **Total: ~$150 + $10/year**

### Cloud Storage
- Google Drive (2TB): $10/month = $120/year
- Dropbox Plus (2TB): $12/month = $144/year
- **Total: $120-144/year**

**Payback: ~1.5 years**
Plus: You own your data!

## Use Cases

- File server for family
- Photo storage
- Video library
- Document backup
- Time Machine target
- Replace cloud storage
- Media server storage
- Development file sharing
- Small business NAS

## Capacity Expansion

### Add Drives
- Multiple USB drives
- USB hub (powered!)
- RAID expansion
- Replace with larger drive

### Cloud Hybrid
- Local + cloud backup
- Sync important files
- Best of both worlds

## Resources

- [OpenMediaVault](https://www.openmediavault.org/)
- [Nextcloud](https://nextcloud.com/)
- [Samba Documentation](https://www.samba.org/)
- [r/HomeServer](https://reddit.com/r/homeserver)
