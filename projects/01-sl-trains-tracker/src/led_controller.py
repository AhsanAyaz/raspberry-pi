"""
LED Controller for Raspberry Pi GPIO
Handles LED flashing patterns for train alerts
"""

import logging
import threading
import time
from typing import Optional

try:
    import RPi.GPIO as GPIO
    GPIO_AVAILABLE = True
except (ImportError, RuntimeError):
    GPIO_AVAILABLE = False
    print("Warning: RPi.GPIO not available. LED functions will be simulated.")


class LEDController:
    """Controls LED on Raspberry Pi GPIO pin"""

    def __init__(self, gpio_pin: int = 17, test_mode: bool = False):
        """
        Initialize LED controller

        Args:
            gpio_pin: BCM GPIO pin number
            test_mode: If True, simulate LED without GPIO
        """
        self.gpio_pin = gpio_pin
        self.test_mode = test_mode or not GPIO_AVAILABLE
        self.logger = logging.getLogger(__name__)

        self._flash_thread: Optional[threading.Thread] = None
        self._stop_flash = threading.Event()
        self._current_frequency = 0
        self._is_on = False

        if not self.test_mode:
            try:
                GPIO.setmode(GPIO.BCM)
                GPIO.setwarnings(False)
                GPIO.setup(self.gpio_pin, GPIO.OUT)
                GPIO.output(self.gpio_pin, GPIO.LOW)
                self.logger.info(f"LED controller initialized on GPIO {self.gpio_pin}")
            except Exception as e:
                self.logger.error(f"Failed to initialize GPIO: {e}")
                self.test_mode = True
                self.logger.warning("Falling back to test mode")
        else:
            self.logger.info("LED controller running in test mode (no GPIO)")

    def on(self):
        """Turn LED on solid"""
        self.stop_flash()
        self._set_led(True)
        self.logger.debug("LED: ON (solid)")

    def off(self):
        """Turn LED off"""
        self.stop_flash()
        self._set_led(False)
        self.logger.debug("LED: OFF")

    def flash(self, frequency: float = 1.0):
        """
        Flash LED at specified frequency

        Args:
            frequency: Flashes per second (Hz)
        """
        # If already flashing at this frequency, don't restart
        if self._flash_thread and self._flash_thread.is_alive():
            if abs(self._current_frequency - frequency) < 0.1:
                return

        self.stop_flash()
        self._current_frequency = frequency
        self._stop_flash.clear()

        self._flash_thread = threading.Thread(
            target=self._flash_loop,
            args=(frequency,),
            daemon=True
        )
        self._flash_thread.start()
        self.logger.debug(f"LED: FLASHING at {frequency} Hz")

    def stop_flash(self):
        """Stop flashing LED"""
        if self._flash_thread and self._flash_thread.is_alive():
            self._stop_flash.set()
            self._flash_thread.join(timeout=2)
        self._set_led(False)

    def _flash_loop(self, frequency: float):
        """
        Internal flash loop running in thread

        Args:
            frequency: Flash frequency in Hz
        """
        period = 1.0 / frequency
        half_period = period / 2

        while not self._stop_flash.is_set():
            self._set_led(True)
            if self._stop_flash.wait(timeout=half_period):
                break

            self._set_led(False)
            if self._stop_flash.wait(timeout=half_period):
                break

    def _set_led(self, state: bool):
        """
        Set LED state

        Args:
            state: True for on, False for off
        """
        self._is_on = state

        if self.test_mode:
            # In test mode, just log
            if state != self._is_on:
                symbol = "●" if state else "○"
                print(f"LED: {symbol}", end="\r")
        else:
            try:
                GPIO.output(self.gpio_pin, GPIO.HIGH if state else GPIO.LOW)
            except Exception as e:
                self.logger.error(f"Error setting LED state: {e}")

    def cleanup(self):
        """Clean up GPIO resources"""
        self.stop_flash()
        if not self.test_mode:
            try:
                GPIO.cleanup(self.gpio_pin)
                self.logger.info("GPIO cleanup complete")
            except Exception as e:
                self.logger.error(f"Error during GPIO cleanup: {e}")

    def get_status(self) -> dict:
        """
        Get current LED status

        Returns:
            Dictionary with LED state information
        """
        is_flashing = self._flash_thread and self._flash_thread.is_alive()

        return {
            'is_on': self._is_on,
            'is_flashing': is_flashing,
            'frequency': self._current_frequency if is_flashing else 0,
            'gpio_pin': self.gpio_pin,
            'test_mode': self.test_mode
        }

    def test_pattern(self):
        """Run a test pattern to verify LED is working"""
        self.logger.info("Running LED test pattern...")

        print("\nLED Test Pattern")
        print("=" * 40)

        # Solid on
        print("1. Solid ON for 2 seconds...")
        self.on()
        time.sleep(2)

        # Solid off
        print("2. OFF for 1 second...")
        self.off()
        time.sleep(1)

        # Slow flash
        print("3. Slow flash (1 Hz) for 3 seconds...")
        self.flash(1.0)
        time.sleep(3)

        # Medium flash
        print("4. Medium flash (2 Hz) for 3 seconds...")
        self.flash(2.0)
        time.sleep(3)

        # Fast flash
        print("5. Fast flash (4 Hz) for 3 seconds...")
        self.flash(4.0)
        time.sleep(3)

        # Off
        print("6. OFF")
        self.off()

        print("=" * 40)
        print("Test complete!\n")


class TrainAlertLED(LEDController):
    """LED controller with train-specific alert logic"""

    def __init__(
        self,
        gpio_pin: int = 17,
        test_mode: bool = False,
        flash_slow: float = 1.0,
        flash_medium: float = 2.0,
        flash_fast: float = 4.0
    ):
        """
        Initialize train alert LED

        Args:
            gpio_pin: BCM GPIO pin
            test_mode: Test mode flag
            flash_slow: Slow flash frequency (Hz)
            flash_medium: Medium flash frequency (Hz)
            flash_fast: Fast flash frequency (Hz)
        """
        super().__init__(gpio_pin, test_mode)
        self.flash_slow = flash_slow
        self.flash_medium = flash_medium
        self.flash_fast = flash_fast

    def update_for_train(self, minutes_away: Optional[int]):
        """
        Update LED based on train arrival time

        Args:
            minutes_away: Minutes until train arrives (None = no alert)
        """
        if minutes_away is None:
            self.off()
            return

        if minutes_away <= 0:
            # Train is here now
            self.on()
        elif minutes_away < 2:
            # Very close - fast flash
            self.flash(self.flash_fast)
        elif minutes_away < 5:
            # Close - medium flash
            self.flash(self.flash_medium)
        else:
            # Approaching - slow flash
            self.flash(self.flash_slow)


if __name__ == "__main__":
    # Test script
    import sys

    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    test_mode = '--test' in sys.argv

    print("\n🔴 LED Controller Test\n")

    if test_mode:
        print("Running in TEST MODE (no GPIO)")
    else:
        print("Running with GPIO")
        print("Make sure LED is connected to GPIO 17")

    led = LEDController(gpio_pin=17, test_mode=test_mode)

    try:
        led.test_pattern()

        # Test train alerts
        print("\nTesting train alert patterns:")
        print("=" * 40)

        train_led = TrainAlertLED(gpio_pin=17, test_mode=test_mode)

        for minutes in [10, 4, 1, 0, None]:
            if minutes is None:
                print("\nNo trains - LED should be OFF")
            else:
                print(f"\nTrain in {minutes} minutes")
            train_led.update_for_train(minutes)
            time.sleep(3)

        print("=" * 40)
        print("\nTest complete!")

    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
    finally:
        led.cleanup()
        print("Cleanup complete")
