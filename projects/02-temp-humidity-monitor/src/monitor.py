#!/usr/bin/env python3
"""
Temperature and Humidity Monitor
Logs DHT11/DHT22 sensor data
"""

import argparse
import csv
import logging
import time
import yaml
from datetime import datetime
from pathlib import Path

try:
    import Adafruit_DHT
    SENSOR_AVAILABLE = True
except ImportError:
    SENSOR_AVAILABLE = False
    print("Warning: Adafruit_DHT not available. Install with: pip3 install Adafruit-DHT")


class TempHumidityMonitor:
    """Monitor temperature and humidity"""

    SENSOR_TYPES = {
        'DHT11': Adafruit_DHT.DHT11 if SENSOR_AVAILABLE else None,
        'DHT22': Adafruit_DHT.DHT22 if SENSOR_AVAILABLE else None,
        'AM2302': Adafruit_DHT.AM2302 if SENSOR_AVAILABLE else None,
    }

    def __init__(self, config_path='config.yml'):
        """Initialize monitor"""
        self.config = self._load_config(config_path)
        self.logger = self._setup_logging()

        # Get sensor type
        sensor_type = self.config['sensor']['type']
        self.sensor = self.SENSOR_TYPES.get(sensor_type)
        if not self.sensor:
            raise ValueError(f"Unknown sensor type: {sensor_type}")

        self.gpio_pin = self.config['sensor']['gpio_pin']

        # Setup data logging
        if self.config['logging']['enabled']:
            self.log_file = Path(self.config['logging']['file'])
            self.log_file.parent.mkdir(parents=True, exist_ok=True)
            self._init_csv_log()

        self.logger.info(f"Monitor initialized with {sensor_type} on GPIO {self.gpio_pin}")

    def _load_config(self, config_path):
        """Load configuration"""
        with open(config_path) as f:
            return yaml.safe_load(f)

    def _setup_logging(self):
        """Setup logging"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        return logging.getLogger(__name__)

    def _init_csv_log(self):
        """Initialize CSV log file"""
        if not self.log_file.exists():
            with open(self.log_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['timestamp', 'temperature_c', 'humidity_pct'])

    def read_sensor(self):
        """
        Read sensor data

        Returns:
            Tuple of (temperature_c, humidity_pct) or (None, None)
        """
        if not SENSOR_AVAILABLE:
            # Simulate data for testing
            import random
            return (20 + random.uniform(-5, 10), 50 + random.uniform(-20, 20))

        humidity, temperature = Adafruit_DHT.read_retry(self.sensor, self.gpio_pin)

        if humidity is not None and temperature is not None:
            return (round(temperature, 1), round(humidity, 1))
        else:
            self.logger.warning("Failed to read sensor")
            return (None, None)

    def log_reading(self, temperature, humidity):
        """Log reading to CSV"""
        if not self.config['logging']['enabled']:
            return

        timestamp = datetime.now().isoformat()

        with open(self.log_file, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([timestamp, temperature, humidity])

    def check_alerts(self, temperature, humidity):
        """Check if values exceed thresholds"""
        if not self.config['alerts']['enabled']:
            return

        alerts = []

        if temperature > self.config['alerts']['temp_high']:
            alerts.append(f"High temperature: {temperature}°C")
        elif temperature < self.config['alerts']['temp_low']:
            alerts.append(f"Low temperature: {temperature}°C")

        if humidity > self.config['alerts']['humidity_high']:
            alerts.append(f"High humidity: {humidity}%")
        elif humidity < self.config['alerts']['humidity_low']:
            alerts.append(f"Low humidity: {humidity}%")

        for alert in alerts:
            self.logger.warning(f"ALERT: {alert}")

    def print_reading(self, temperature, humidity):
        """Print reading to console"""
        if temperature is not None and humidity is not None:
            print(f"🌡️  {temperature}°C  💧 {humidity}%  ({datetime.now().strftime('%H:%M:%S')})")
        else:
            print("❌ Failed to read sensor")

    def run_once(self):
        """Take one reading"""
        temp, humidity = self.read_sensor()
        self.print_reading(temp, humidity)

        if temp is not None:
            self.log_reading(temp, humidity)
            self.check_alerts(temp, humidity)

    def run(self):
        """Continuous monitoring"""
        interval = self.config['sensor']['read_interval']
        self.logger.info(f"Starting continuous monitoring (interval: {interval}s)")

        try:
            while True:
                self.run_once()
                time.sleep(interval)
        except KeyboardInterrupt:
            self.logger.info("Monitoring stopped by user")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Temperature & Humidity Monitor")
    parser.add_argument('--config', default='config.yml', help='Config file')
    parser.add_argument('--once', action='store_true', help='Single reading')
    parser.add_argument('--web', action='store_true', help='Start web dashboard')

    args = parser.parse_args()

    monitor = TempHumidityMonitor(args.config)

    if args.web:
        from web_dashboard import start_dashboard
        start_dashboard(monitor)
    elif args.once:
        monitor.run_once()
    else:
        monitor.run()


if __name__ == "__main__":
    main()
