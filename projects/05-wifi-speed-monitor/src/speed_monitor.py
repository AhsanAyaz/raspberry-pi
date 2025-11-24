#!/usr/bin/env python3
"""WiFi Speed Monitor"""

import speedtest
import csv
import time
from datetime import datetime
from pathlib import Path

DATA_FILE = Path("data/speed_log.csv")
DATA_FILE.parent.mkdir(exist_ok=True)

def init_log():
    """Initialize CSV log"""
    if not DATA_FILE.exists():
        with open(DATA_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['timestamp', 'download_mbps', 'upload_mbps', 'ping_ms'])

def run_speed_test():
    """Run speed test"""
    print("🌐 Running speed test...")
    st = speedtest.Speedtest()
    st.get_best_server()

    print("  ⬇️  Testing download...")
    download = st.download() / 1_000_000  # Convert to Mbps

    print("  ⬆️  Testing upload...")
    upload = st.upload() / 1_000_000

    ping = st.results.ping

    return download, upload, ping

def log_result(download, upload, ping):
    """Log result to CSV"""
    timestamp = datetime.now().isoformat()
    with open(DATA_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, round(download, 2), round(upload, 2), round(ping, 2)])

def print_result(download, upload, ping):
    """Print formatted result"""
    print("\n" + "="*50)
    print(f"📊 Speed Test Results - {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("="*50)
    print(f"  ⬇️  Download: {download:.2f} Mbps")
    print(f"  ⬆️  Upload:   {upload:.2f} Mbps")
    print(f"  📡 Ping:      {ping:.2f} ms")
    print("="*50 + "\n")

def main():
    """Main loop"""
    init_log()

    print("📶 WiFi Speed Monitor")
    print("Press Ctrl+C to stop\n")

    while True:
        try:
            download, upload, ping = run_speed_test()
            print_result(download, upload, ping)
            log_result(download, upload, ping)

            print("💤 Waiting 60 minutes until next test...")
            time.sleep(3600)  # 1 hour

        except KeyboardInterrupt:
            print("\n👋 Stopped by user")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            time.sleep(300)  # Wait 5 min on error

if __name__ == "__main__":
    main()
