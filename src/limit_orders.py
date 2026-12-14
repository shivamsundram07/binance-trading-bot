# Usage: python src/limit_orders.py BTCUSDT BUY 0.001 42000 --api-key <KEY> --api-secret <SECRET> [--time-in-force GTC] [--testnet]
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

def validate_price(pstr):
    p = float(pstr)
    if p <= 0:
        raise ValueError('Price must be > 0')
    return p

def main():
    p = argparse.ArgumentParser(description='Place a LIMIT order on Binance USD-M Futures')
    p.add_argument('symbol')
    p.add_argument('side')
    p.add_argument('quantity')
    p.add_argument('price')
    p.add_argument('--time-in-force', default='GTC', choices=['GTC','IOC','FOK'])
    p.add_argument('--api-key', required=True)
    p.add_argument('--api-secret', required=True)
    p.add_argument('--testnet', action='store_true')
    args = p.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price)
    except Exception as e:
        logging.error('Validation error: %s', e)
        print('Validation error:', e)
        sys.exit(1)

    base = 'https://testnet.binancefuture.com' if args.testnet else 'https://fapi.binance.com'
    client = BinanceFuturesClient(args.api_key, args.api_secret, base_url=base)

    try:
        logging.info('Placing LIMIT %s %s %s @ %s', side, symbol, quantity, price)
        resp = client.new_order(symbol=symbol, side=side, type='LIMIT', timeInForce=args.time_in_force, quantity=quantity, price=price)
        logging.info('Order response: %s', resp)
        print('Order placed:', resp)
    except Exception as e:
        logging.exception('Order failed: %s', e)
        print('Order failed:', e)

if __name__ == '__main__':
    main()
