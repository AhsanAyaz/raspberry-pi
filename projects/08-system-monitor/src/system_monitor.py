#!/usr/bin/env python3
"""Raspberry Pi System Monitor"""

import psutil
import time
from datetime import datetime

def get_cpu_temp():
    """Get CPU temperature"""
    try:
        with open('/sys/class/thermal/thermal_zone0/temp') as f:
            return float(f.read()) / 1000
    except:
        return 0

def print_stats():
    """Print system stats"""
    cpu_percent = psutil.cpu_percent(interval=1)
    cpu_temp = get_cpu_temp()
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')

    print("\n" + "="*50)
    print(f"📊 System Monitor - {datetime.now().strftime('%H:%M:%S')}")
    print("="*50)
    print(f"🔥 CPU:         {cpu_percent:.1f}%")
    print(f"🌡️  Temperature: {cpu_temp:.1f}°C")
    print(f"💾 RAM:         {memory.percent:.1f}% ({memory.used/1e9:.1f}GB / {memory.total/1e9:.1f}GB)")
    print(f"💿 Disk:        {disk.percent:.1f}% ({disk.used/1e9:.1f}GB / {disk.total/1e9:.1f}GB)")
    print("="*50)

    # Warnings
    if cpu_temp > 70:
        print("⚠️  WARNING: High CPU temperature!")
    if memory.percent > 85:
        print("⚠️  WARNING: High memory usage!")
    if disk.percent > 90:
        print("⚠️  WARNING: Low disk space!")

def main():
    """Main loop"""
    print("🖥️  Raspberry Pi System Monitor")
    print("Press Ctrl+C to stop\n")

    try:
        while True:
            print_stats()
            time.sleep(5)
    except KeyboardInterrupt:
        print("\n\n👋 Stopped")

if __name__ == "__main__":
    main()
