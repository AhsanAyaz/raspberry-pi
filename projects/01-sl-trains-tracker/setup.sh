#!/bin/bash
# Setup script for SL Trains Tracker

set -e

echo "================================"
echo "SL Trains Tracker - Setup"
echo "================================"
echo

# Check if running on Raspberry Pi
if [ ! -f /proc/device-tree/model ] || ! grep -q "Raspberry Pi" /proc/device-tree/model; then
    echo "⚠️  Warning: This doesn't appear to be a Raspberry Pi"
    echo "   LED features may not work, but you can still use test mode"
    echo
fi

# Check Python version
echo "Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "Found Python $PYTHON_VERSION"
echo

# Install system dependencies
echo "Installing system dependencies..."
sudo apt-get update
sudo apt-get install -y python3-pip python3-dev python3-rpi.gpio

# Install Python packages
echo
echo "Installing Python dependencies..."
pip3 install -r requirements.txt

# Create config if it doesn't exist
if [ ! -f config.yml ]; then
    echo
    echo "Creating config.yml from template..."
    cp config.example.yml config.yml
    echo "✅ Created config.yml"
    echo
    echo "⚠️  IMPORTANT: Edit config.yml and add your API key!"
    echo "   Get your API key from: https://www.trafiklab.se/"
    echo
else
    echo
    echo "✅ config.yml already exists"
    echo
fi

# Make scripts executable
chmod +x setup.sh
chmod +x src/train_tracker.py

echo "================================"
echo "Setup Complete!"
echo "================================"
echo
echo "Next steps:"
echo "1. Get API key from https://www.trafiklab.se/"
echo "   - Create account"
echo "   - Subscribe to 'SL Realtidsinformation 4' (free)"
echo "   - Copy your API key"
echo
echo "2. Edit config.yml and add your API key:"
echo "   nano config.yml"
echo
echo "3. Test without LED:"
echo "   python3 src/train_tracker.py --test"
echo
echo "4. Test LED (requires GPIO):"
echo "   sudo python3 src/train_tracker.py --test-led"
echo
echo "5. Run the tracker:"
echo "   sudo python3 src/train_tracker.py"
echo
echo "6. Run with web dashboard:"
echo "   sudo python3 src/train_tracker.py --web"
echo
echo "Happy train tracking! 🚆"
