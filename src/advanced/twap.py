import argparse, logging, time, math
from ..binance_client import BinanceFuturesClient as Client

logging.basicConfig(filename='bot.log', level=logging.INFO,
                    format='%(asctime)s | %(levelname)s | %(message)s')

def main():
    p = argparse.ArgumentParser(description='TWAP executor: split quantity into chunks over time')
    p.add_argument('symbol')
    p.add_argument('side', choices=['BUY','SELL'])
    p.add_argument('total_quantity', type=float)
    p.add_argument('--chunks', type=int, default=5)
    p.add_argument('--duration', type=int, default=60, help='seconds to run TWAP over')
    p.add_argument('--api-key', required=True)
    p.add_argument('--api-secret', required=True)
    p.add_argument('--testnet', action='store_true')
    args = p.parse_args()

    base = 'https://testnet.binancefuture.com' if args.testnet else 'https://fapi.binance.com'
    client = Client(args.api_key, args.api_secret, base_url=base)

    qty_per = args.total_quantity / args.chunks
    delay = args.duration / args.chunks
    logging.info('Starting TWAP %s %s total=%s chunks=%s duration=%s', args.symbol, args.side, args.total_quantity, args.chunks, args.duration)
    for i in range(args.chunks):
        try:
            logging.info('TWAP chunk %d/%d: placing MARKET %s %s', i+1, args.chunks, args.side, qty_per)
            resp = client.new_order(symbol=args.symbol, side=args.side, type='MARKET', quantity=round(qty_per,8))
            logging.info('TWAP chunk response: %s', resp)
        except Exception as e:
            logging.exception('TWAP chunk failed: %s', e)
        if i < args.chunks - 1:
            time.sleep(delay)
    print('TWAP completed (see bot.log for details).')

if __name__ == '__main__':
    main()
