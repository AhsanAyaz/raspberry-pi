#!/usr/bin/env python3
"""
SL Trains Tracker - Main Application
Monitors train arrivals and controls LED alerts
"""

import argparse
import logging
import signal
import sys
import time
import yaml
from datetime import datetime, time as dt_time
from pathlib import Path
from typing import Optional, Dict, List

from sl_api import SLAPIClient
from led_controller import TrainAlertLED


class TrainTracker:
    """Main train tracking application"""

    def __init__(self, config_path: str = "config.yml"):
        """
        Initialize train tracker

        Args:
            config_path: Path to configuration file
        """
        self.config = self._load_config(config_path)
        self.logger = self._setup_logging()
        self.running = False

        # Initialize SL API client
        api_key = self.config['sl_api']['key']
        if api_key == "YOUR_API_KEY_HERE":
            self.logger.error("Please configure your API key in config.yml")
            sys.exit(1)

        self.sl_client = SLAPIClient(api_key)

        # Initialize LED controller
        led_config = self.config['led']
        self.led = TrainAlertLED(
            gpio_pin=led_config['gpio_pin'],
            test_mode=self.config.get('test_mode', False),
            flash_slow=led_config.get('flash_slow', 1.0),
            flash_medium=led_config.get('flash_medium', 2.0),
            flash_fast=led_config.get('flash_fast', 4.0)
        )

        # State tracking
        self.train_history: List[Dict] = []
        self.last_alert_time: Optional[datetime] = None
        self.current_train: Optional[Dict] = None

        self.logger.info("Train Tracker initialized")
        self.logger.info(f"Monitoring station: {self.config['sl_api']['site_id']}")

    def _load_config(self, config_path: str) -> Dict:
        """Load configuration from YAML file"""
        try:
            with open(config_path, 'r') as f:
                config = yaml.safe_load(f)
            return config
        except FileNotFoundError:
            print(f"Error: Config file not found: {config_path}")
            print("Copy config.example.yml to config.yml and configure it")
            sys.exit(1)
        except yaml.YAMLError as e:
            print(f"Error parsing config file: {e}")
            sys.exit(1)

    def _setup_logging(self) -> logging.Logger:
        """Setup logging configuration"""
        log_config = self.config.get('logging', {})
        level = getattr(logging, log_config.get('level', 'INFO'))

        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

        logger = logging.getLogger('TrainTracker')
        logger.setLevel(level)

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        # File handler (if configured)
        log_file = log_config.get('file')
        if log_file:
            try:
                file_handler = logging.FileHandler(log_file)
                file_handler.setFormatter(formatter)
                logger.addHandler(file_handler)
            except Exception as e:
                logger.warning(f"Could not create log file {log_file}: {e}")

        return logger

    def is_active_time(self) -> bool:
        """
        Check if current time is within active hours/days

        Returns:
            True if alerts should be active
        """
        alerts_config = self.config.get('alerts', {})

        # Check active days
        active_days = alerts_config.get('active_days', [])
        if active_days:
            today = datetime.now().isoweekday()  # 1=Monday, 7=Sunday
            if today not in active_days:
                return False

        # Check active hours
        active_hours = alerts_config.get('active_hours', {})
        if active_hours:
            now = datetime.now().time()
            start = dt_time(active_hours.get('start', 0), 0)
            end = dt_time(active_hours.get('end', 23), 59)

            if not (start <= now <= end):
                return False

        return True

    def get_next_trains(self) -> List[Dict]:
        """
        Fetch next trains from API

        Returns:
            List of upcoming trains
        """
        api_config = self.config['sl_api']
        filter_config = self.config.get('train_filter', {})

        trains = self.sl_client.get_next_trains(
            site_id=api_config['site_id'],
            time_window=api_config.get('time_window', 60),
            line_filter=filter_config.get('lines'),
            direction_filter=filter_config.get('directions'),
            exclude_destinations=filter_config.get('exclude_destinations'),
            limit=10
        )

        return trains

    def update_led_for_trains(self, trains: List[Dict]):
        """
        Update LED based on train arrivals

        Args:
            trains: List of upcoming trains
        """
        if not trains:
            self.led.off()
            self.current_train = None
            return

        # Get the next train
        next_train = trains[0]
        minutes_away = next_train['minutes_away']

        # Check if within alert threshold
        alert_minutes = self.config['led']['alert_minutes']

        if minutes_away is not None and minutes_away <= alert_minutes:
            self.led.update_for_train(minutes_away)
            self.current_train = next_train

            # Log if this is a new alert
            if (not self.last_alert_time or
                (datetime.now() - self.last_alert_time).seconds > 60):
                self.logger.info(
                    f"⚠️  ALERT: Line {next_train['line']} to {next_train['destination']} "
                    f"in {minutes_away} min"
                )
                self.last_alert_time = datetime.now()
        else:
            self.led.off()
            self.current_train = None

    def print_trains(self, trains: List[Dict]):
        """
        Print trains to console

        Args:
            trains: List of trains to print
        """
        if not trains:
            print("No trains found in the next hour")
            return

        print("\n" + "=" * 60)
        print(f"🚆  Next trains from Station {self.config['sl_api']['site_id']}")
        print(f"    {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)

        for i, train in enumerate(trains[:5], 1):
            line = train['line']
            dest = train['destination']
            display = train['display_time']
            mins = train['minutes_away']

            alert = ""
            if mins is not None and mins <= self.config['led']['alert_minutes']:
                alert = " 🔴 ALERT"

            print(f"{i}. Line {line:>3} to {dest:<20} - {display:>8}{alert}")

        print("=" * 60 + "\n")

    def run_once(self):
        """Run one update cycle"""
        try:
            # Check if we should be active
            if not self.is_active_time():
                self.led.off()
                self.logger.debug("Outside active hours/days")
                return

            # Fetch trains
            trains = self.get_next_trains()

            # Update LED
            self.update_led_for_trains(trains)

            # Print to console (if not daemon)
            if not self.config.get('daemon_mode', False):
                self.print_trains(trains)

            # Store in history
            if trains:
                self.train_history.append({
                    'timestamp': datetime.now().isoformat(),
                    'trains': trains[:3]  # Keep top 3
                })

                # Limit history size
                max_history = self.config.get('logging', {}).get('history_size', 100)
                if len(self.train_history) > max_history:
                    self.train_history = self.train_history[-max_history:]

        except Exception as e:
            self.logger.error(f"Error in update cycle: {e}", exc_info=True)

    def run(self):
        """Main run loop"""
        self.running = True
        poll_interval = self.config['sl_api'].get('poll_interval', 30)

        self.logger.info("🚀 Train Tracker started")
        self.logger.info(f"📡 Polling every {poll_interval} seconds")

        try:
            while self.running:
                self.run_once()
                time.sleep(poll_interval)

        except KeyboardInterrupt:
            self.logger.info("Received interrupt signal")
        finally:
            self.shutdown()

    def shutdown(self):
        """Clean shutdown"""
        self.logger.info("Shutting down...")
        self.running = False
        self.led.cleanup()
        self.logger.info("Shutdown complete")

    def test_mode(self):
        """Run in test mode - single check without LED"""
        self.logger.info("Running in test mode (no LED control)")
        trains = self.get_next_trains()
        self.print_trains(trains)

        if trains:
            next_train = trains[0]
            mins = next_train['minutes_away']
            if mins is not None and mins <= self.config['led']['alert_minutes']:
                print(f"✅ Would trigger LED alert (train in {mins} min)")
            else:
                print("ℹ️  No LED alert (train too far away)")
        else:
            print("ℹ️  No trains to track")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="SL Trains Tracker with LED alerts"
    )
    parser.add_argument(
        '--config',
        default='config.yml',
        help='Path to config file (default: config.yml)'
    )
    parser.add_argument(
        '--test',
        action='store_true',
        help='Test mode: check trains once without LED'
    )
    parser.add_argument(
        '--test-led',
        action='store_true',
        help='Test LED patterns'
    )
    parser.add_argument(
        '--daemon',
        action='store_true',
        help='Run as daemon (no console output)'
    )
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Verbose logging'
    )
    parser.add_argument(
        '--web',
        action='store_true',
        help='Start web dashboard'
    )
    parser.add_argument(
        '--port',
        type=int,
        default=8080,
        help='Web dashboard port (default: 8080)'
    )

    args = parser.parse_args()

    # Load config and override with args
    try:
        with open(args.config, 'r') as f:
            config = yaml.safe_load(f)
    except FileNotFoundError:
        print(f"Error: Config file not found: {args.config}")
        print("Copy config.example.yml to config.yml and configure it")
        sys.exit(1)

    if args.verbose:
        config['logging']['level'] = 'DEBUG'

    if args.daemon:
        config['daemon_mode'] = True

    if args.test:
        config['test_mode'] = True

    # Save modified config temporarily
    temp_config_path = '/tmp/train_tracker_config.yml'
    with open(temp_config_path, 'w') as f:
        yaml.dump(config, f)

    # Test LED only
    if args.test_led:
        led = TrainAlertLED(
            gpio_pin=config['led']['gpio_pin'],
            test_mode=False
        )
        try:
            led.test_pattern()
        finally:
            led.cleanup()
        return

    # Create tracker
    tracker = TrainTracker(temp_config_path)

    # Setup signal handlers
    def signal_handler(signum, frame):
        tracker.shutdown()
        sys.exit(0)

    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    # Start web dashboard if requested
    if args.web:
        from web_dashboard import start_dashboard
        import threading

        dashboard_thread = threading.Thread(
            target=start_dashboard,
            args=(tracker, args.port),
            daemon=True
        )
        dashboard_thread.start()
        print(f"🌐 Web dashboard: http://0.0.0.0:{args.port}")

    # Run
    if args.test:
        tracker.test_mode()
    else:
        tracker.run()


if __name__ == "__main__":
    main()
