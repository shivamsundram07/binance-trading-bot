# Usage: python src/market_orders.py BTCUSDT BUY 0.001 --api-key <KEY> --api-secret <SECRET> [--testnet]
import argparse, logging, sys
from binance_client import BinanceFuturesClient

logging.basicConfig(filename='bot.log', level=logging.INFO,
                    format='%(asctime)s | %(levelname)s | %(message)s')

def validate_symbol(s):
    if not s.isalnum():
        raise ValueError('Symbol must be alphanumeric, e.g., BTCUSDT')
    return s.upper()

def validate_side(s):
    s_upper = s.upper()
    if s_upper not in ('BUY','SELL'):
        raise ValueError('Side must be BUY or SELL')
    return s_upper

def validate_quantity(qstr):
    q = float(qstr)
    if q <= 0:
        raise ValueError('Quantity must be > 0')
    return q

def main():
    p = argparse.ArgumentParser(description='Place a MARKET order on Binance USD-M Futures')
    p.add_argument('symbol')
    p.add_argument('side')
    p.add_argument('quantity')
    p.add_argument('--api-key', required=True)
    p.add_argument('--api-secret', required=True)
    p.add_argument('--testnet', action='store_true')
    args = p.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        quantity = validate_quantity(args.quantity)
    except Exception as e:
        logging.error('Validation error: %s', e)
        print('Validation error:', e)
        sys.exit(1)

    base = 'https://testnet.binancefuture.com' if args.testnet else 'https://fapi.binance.com'
    client = BinanceFuturesClient(args.api_key, args.api_secret, base_url=base)

    try:
        logging.info('Placing MARKET %s %s %s', side, symbol, quantity)
        resp = client.new_order(symbol=symbol, side=side, type='MARKET', quantity=quantity)
        logging.info('Order response: %s', resp)
        print('Order placed:', resp)
    except Exception as e:
        logging.exception('Order failed: %s', e)
        print('Order failed:', e)

if __name__ == '__main__':
    main()
