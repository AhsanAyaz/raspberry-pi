# ₿ Bitcoin Price Ticker

Real-time cryptocurrency price display - track your investments!

## Features (No Hardware Needed!)

- Real-time crypto prices
- Multiple cryptocurrencies
- Price alerts
- Historical charts
- Portfolio tracking
- Web dashboard
- Optional: LED matrix or LCD display
- Price change notifications
- Market cap and volume

## Supported Coins

- Bitcoin (BTC)
- Ethereum (ETH)
- Litecoin (LTC)
- Ripple (XRP)
- And 1000+ more via CoinGecko API

## Installation

```bash
pip3 install -r requirements.txt
python3 src/crypto_ticker.py
```

## Configuration

```yaml
api:
  provider: "coingecko"  # Free, no API key needed
  # Or coinmarketcap (requires API key)

coins:
  - symbol: "BTC"
    name: "Bitcoin"
    amount: 0.01  # Your holdings

  - symbol: "ETH"
    name: "Ethereum"
    amount: 0.5

  - symbol: "DOGE"
    name: "Dogecoin"
    amount: 1000

currency: "USD"  # or EUR, SEK, etc.

update_interval: 60  # seconds

alerts:
  - coin: "BTC"
    condition: "above"
    price: 50000
    notification: "email"

  - coin: "ETH"
    condition: "below"
    price: 2000
    notification: "telegram"

display:
  web_port: 5000
  console_output: true
```

## Usage

```bash
# Console ticker
python3 src/crypto_ticker.py

# Web dashboard
python3 src/crypto_ticker.py --web

# Single price check
python3 src/crypto_ticker.py --coin BTC --once

# With LED matrix display
python3 src/crypto_ticker.py --led-matrix
```

## Web Dashboard

Access at `http://raspberrypi.local:5000`

Features:
- Live price updates
- Price charts (1h, 24h, 7d, 30d)
- Portfolio value
- Profit/loss calculation
- Market summary
- Top gainers/losers
- News feed

## Price Alerts

Get notified via:
- Email
- Telegram bot
- SMS (via Twilio)
- Push notification
- Desktop notification
- LED flash
- Sound alert

Example Telegram bot:
```yaml
telegram:
  enabled: true
  bot_token: "YOUR_BOT_TOKEN"
  chat_id: "YOUR_CHAT_ID"
```

## Portfolio Tracking

```yaml
portfolio:
  - coin: "BTC"
    amount: 0.5
    buy_price: 30000
    buy_date: "2024-01-01"

  - coin: "ETH"
    amount: 5
    buy_price: 2000
    buy_date: "2024-01-15"
```

Dashboard shows:
- Current value
- Total profit/loss
- Percentage gain/loss
- Per-coin breakdown

## Optional Hardware Displays

### LED Matrix (MAX7219)
Display scrolling prices:
```
Wiring:
VCC → 5V
GND → GND
DIN → GPIO 10 (MOSI)
CS  → GPIO 8 (CE0)
CLK → GPIO 11 (SCLK)
```

### LCD Display (16x2 or 20x4)
Show multiple prices:
```python
# I2C LCD
Line 1: BTC: $45,234
Line 2: ETH: $2,456
```

### OLED Display (SSD1306)
Beautiful graphical display:
```python
# Display:
# - Coin logo
# - Price
# - 24h change %
# - Mini chart
```

## API Providers

### CoinGecko (Free)
- No API key needed
- 50 calls/minute
- 10,000 coins
- Comprehensive data

### CoinMarketCap (Free tier)
- Requires API key
- 333 calls/day free
- Professional data
- More accurate

### Binance API (Free)
- Real-time prices
- No rate limit
- Exchange data only

## Features Implementation

### Price Alerts
```python
if current_price > alert_price:
    send_notification(f"BTC above ${alert_price}!")
```

### Price Drops
```python
if price_change_24h < -10:
    send_alert("BTC dropped 10% in 24h!")
```

### Volume Spikes
```python
if volume_24h > avg_volume * 2:
    send_alert("BTC volume spike detected!")
```

## Historical Data

Store prices for analysis:
```python
# SQLite database
timestamp | coin | price | volume | market_cap
```

Generate reports:
- Daily summaries
- Weekly performance
- Monthly trends
- Export to CSV

## Tax Reporting

Track transactions for taxes:
- Buy/sell records
- Profit calculations
- Cost basis tracking
- Export for tax software

## Advanced Features

### Technical Indicators
- RSI (Relative Strength Index)
- MACD
- Moving averages
- Bollinger bands

### Market Sentiment
- Fear & Greed Index
- Social media mentions
- Trading volume analysis

### Arbitrage Detection
- Compare prices across exchanges
- Alert on opportunities

### DeFi Integration
- DeFi protocol prices
- Yield farming APY
- Liquidity pool stats

## Security Notes

- Don't store private keys
- Use API keys (read-only)
- Secure notifications
- Price data only (no trading)

## Fun Additions

### Price Mood Light
- Green LED when up
- Red LED when down
- RGB for percentage change

### Sound Effects
- Cha-ching on gains
- Sad trombone on losses
- Alarm on big moves

### Voice Announcements
"Bitcoin is now $45,000"

## Use Cases

- Track investments
- Set buy/sell alerts
- Monitor market
- Portfolio management
- Learn about crypto
- Trading assistance
- Educational display
- Office decoration

## Sample Output

```
┌─────────────────────────────────────┐
│  🚀 Crypto Ticker  2024-01-15 10:30 │
├─────────────────────────────────────┤
│ ₿  BTC  $45,234  ▲ +2.5%  24h      │
│ Ξ  ETH  $2,456   ▼ -1.2%  24h      │
│ 🐕 DOGE $0.0842  ▲ +5.3%  24h      │
├─────────────────────────────────────┤
│ Portfolio Value: $48,567            │
│ 24h Change: +$1,234 (+2.6%)         │
└─────────────────────────────────────┘
```

## Legal Disclaimer

This is for informational purposes only.
Not financial advice. DYOR (Do Your Own Research).
