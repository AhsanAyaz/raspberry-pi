# 🌱 Automated Plant Watering System

Keep your plants healthy with automated moisture-based watering.

## Hardware

- Capacitive soil moisture sensor (~$3)
- 5V water pump (~$5)
- Relay module (for pump control)
- Tubing and reservoir
- Power supply for pump

## Wiring

```
Soil Moisture Sensor (Capacitive):
VCC → 3.3V (Pin 1)
GND → GND (Pin 6)
AOUT → GPIO (requires ADC like MCP3008)

Or use I2C moisture sensor:
VCC → 3.3V
GND → GND
SCL → GPIO 3 (Pin 5)
SDA → GPIO 2 (Pin 3)

Relay Module:
VCC → 5V (Pin 2)
GND → GND
IN → GPIO 17 (Pin 11)

Water Pump:
Connect to relay (COM and NO)
Power from external 5V supply
```

## Features

- Moisture level monitoring
- Automated watering based on thresholds
- Multiple plant support
- Watering schedule
- Manual override
- Web dashboard
- History tracking
- Low water alerts
- Email notifications

## Installation

```bash
pip3 install -r requirements.txt
python3 src/plant_watering.py
```

## Configuration

```yaml
plants:
  - name: "Basil"
    moisture_sensor: 0  # ADC channel or I2C address
    pump_gpio: 17
    moisture_min: 30  # %
    moisture_max: 70  # %
    water_duration: 5  # seconds

  - name: "Tomato"
    moisture_sensor: 1
    pump_gpio: 27
    moisture_min: 40
    moisture_max: 80
    water_duration: 10

check_interval: 300  # seconds (5 minutes)

safety:
  max_daily_waterings: 6
  min_water_interval: 3600  # 1 hour between waterings
```

## Safety Features

- Maximum waterings per day
- Minimum time between waterings
- Water reservoir level check
- Pump timeout protection
- Manual disable switch
- Notification before watering

## Sensor Calibration

1. **Dry reading**: Sensor in air
2. **Wet reading**: Sensor in water
3. **Set thresholds**: Based on plant needs

```python
# Calibration
dry_value = 800  # ADC reading in air
wet_value = 400  # ADC reading in water

# Convert to percentage
moisture_percent = (dry_value - reading) / (dry_value - wet_value) * 100
```

## Plant Watering Guides

### Herbs (Basil, Parsley)
- Moisture: 60-80%
- Water when: < 50%

### Succulents (Cactus, Aloe)
- Moisture: 20-40%
- Water when: < 20%

### Vegetables (Tomato, Pepper)
- Moisture: 60-70%
- Water when: < 50%

### Flowers (Most)
- Moisture: 50-70%
- Water when: < 40%

## Web Dashboard

Access at `http://raspberrypi.local:5000`

- Current moisture levels
- Watering history
- Manual watering button
- Adjust thresholds
- View graphs
- System status

## Advanced Features

- Light sensor integration
- Temperature monitoring
- Fertilizer injection
- pH monitoring
- Multiple zones
- Drip irrigation
- Weather-aware watering
- Plant growth tracking

## Troubleshooting

**Sensor reads constant value**
- Check wiring
- Verify sensor power
- Try different ADC channel

**Pump doesn't activate**
- Test relay manually
- Check pump power supply
- Verify GPIO pin
- Test pump separately

**Overwatering**
- Increase moisture threshold
- Reduce watering duration
- Check sensor placement

## Shopping List

- Capacitive moisture sensor: $3
- Relay module: $2
- Water pump: $5
- MCP3008 ADC: $3
- Tubing (1m): $2
- Reservoir: $5 (recycle container)
- **Total: ~$20**

## Use Cases

- Indoor herb garden
- Houseplant care while away
- Greenhouse automation
- Seedling care
- Hydroponic systems
- Balcony garden
- Office plants
