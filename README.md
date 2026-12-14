# Binance Futures Order Bot 
## Contents
- `src/binance_client.py` - Minimal signed REST client for USDⓈ-M Futures.
- `src/market_orders.py` - CLI for placing MARKET orders.
- `src/limit_orders.py` - CLI for placing LIMIT orders.
- `src/advanced/oco.py` - Demonstration of OCO-like TP+SL placement.
- `src/advanced/twap.py` - Simple TWAP executor.
- `bot.log` - Log file (created at runtime).
- `report.pdf` - (stub) include screenshots & explanations before submission.
- `README.md` - this file.

## 🚀 Features

🔐 Secure HMAC-SHA256 signing for Binance REST API

⚙️ MARKET & LIMIT order placement via CLI

🪙 TWAP Strategy – splits large orders over time

🧩 OCO-like Orders – automatic Take-Profit & Stop-Loss example

🧾 Detailed logging of every request & response

✅ Input validation for all order parameters

🧠 Simple modular design with easy-to-extend architecture

## Quick setup
1. Python 3.8+
2. Install dependencies:
   ```bash
   pip install requests
   ```
3. Obtain Binance API Key & Secret and enable Futures trading. **Use Testnet for development.**

## Example usage (Testnet)
```bash
# MARKET order
python src/market_orders.py BTCUSDT BUY 0.001 --api-key YOUR_KEY --api-secret YOUR_SECRET --testnet

# LIMIT order
python src/limit_orders.py BTCUSDT SELL 0.001 50000 --api-key YOUR_KEY --api-secret YOUR_SECRET --testnet

# TWAP (split into 6 chunks over 120s)
python -m src.advanced.twap BTCUSDT BUY 0.06 --chunks 6 --duration 120 --api-key YOUR_KEY --api-secret YOUR_SECRET --testnet
```

## Notes & Security
- Do **not** hardcode API keys in source; pass via CLI or environment variables.
- This project uses direct REST signing to reduce external dependency friction.
- For production-grade bots you will want robust websocket user data stream handling,
  order book checks, position sizing, rate-limit management, retries, tests, and safety guards.
