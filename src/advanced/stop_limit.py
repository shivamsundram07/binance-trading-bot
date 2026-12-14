# Usage:
# python -m src.advanced.stop_limit BTCUSDT BUY 0.001 --stop 60000 --limit 60100 \
#     --api-key YOUR_KEY --api-secret YOUR_SECRET --time-in-force GTC --testnet

import argparse
import logging
import sys
from ..binance_client import BinanceFuturesClient

logging.basicConfig(
    filename='bot.log',
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s'
)

def validate_symbol(s):
    if not s.isalnum():
        raise ValueError("Symbol must be alphanumeric, e.g. BTCUSDT")
    return s.upper()

def validate_side(s):
    s_upper = s.upper()
    if s_upper not in ('BUY', 'SELL'):
        raise ValueError("Side must be BUY or SELL")
    return s_upper

def validate_quantity(qstr):
    q = float(qstr)
    if q <= 0:
        raise ValueError("Quantity must be greater than 0")
    return q

def validate_price(pstr, label):
    p = float(pstr)
    if p <= 0:
        raise ValueError(f"{label} price must be greater than 0")
    return p

def main():
    parser = argparse.ArgumentParser(
        description="Place a STOP-LIMIT order on Binance USDⓈ-M Futures"
    )
    parser.add_argument("symbol", help="Trading pair symbol, e.g. BTCUSDT")
    parser.add_argument("side", help="Order side: BUY or SELL")
    parser.add_argument("quantity", help="Quantity to trade")
    parser.add_argument("--stop", required=True, help="Stop (trigger) price")
    parser.add_argument("--limit", required=True, help="Limit price for the order")
    parser.add_argument("--time-in-force", default="GTC", choices=["GTC", "IOC", "FOK"])
    parser.add_argument("--api-key", required=True)
    parser.add_argument("--api-secret", required=True)
    parser.add_argument("--testnet", action="store_true", help="Use Binance Testnet")
    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        quantity = validate_quantity(args.quantity)
        stop_price = validate_price(args.stop, "Stop")
        limit_price = validate_price(args.limit, "Limit")
    except Exception as e:
        logging.error("Validation error: %s", e)
        print("Validation error:", e)
        sys.exit(1)

    base_url = "https://testnet.binancefuture.com" if args.testnet else "https://fapi.binance.com"
    client = BinanceFuturesClient(args.api_key, args.api_secret, base_url=base_url)

    try:
        logging.info(
            "Placing STOP-LIMIT %s %s qty=%s stop=%s limit=%s tif=%s",
            side, symbol, quantity, stop_price, limit_price, args.time_in_force
        )
        response = client.new_order(
            symbol=symbol,
            side=side,
            type="STOP_LIMIT",
            quantity=quantity,
            price=limit_price,
            stopPrice=stop_price,
            timeInForce=args.time_in_force
        )
        logging.info("Order response: %s", response)
        print("Order placed:", response)
    except Exception as e:
        logging.exception("Order failed: %s", e)
        print("Order failed:", e)

if __name__ == "__main__":
    main()
