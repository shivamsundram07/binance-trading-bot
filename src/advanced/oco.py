import argparse, logging, time
from ..binance_client import BinanceFuturesClient as Client

logging.basicConfig(filename='bot.log', level=logging.INFO,
                    format='%(asctime)s | %(levelname)s | %(message)s')

def main():
    p = argparse.ArgumentParser(description='Place a simple OCO-like pair for an existing position')
    p.add_argument('symbol')
    p.add_argument('side', choices=['BUY','SELL'])
    p.add_argument('--tp', type=float, required=True, help='Take profit price')
    p.add_argument('--sl', type=float, required=True, help='Stop loss price (trigger)')
    p.add_argument('--api-key', required=True)
    p.add_argument('--api-secret', required=True)
    p.add_argument('--testnet', action='store_true')
    args = p.parse_args()

    base = 'https://testnet.binancefuture.com' if args.testnet else 'https://fapi.binance.com'
    client = Client(args.api_key, args.api_secret, base_url=base)

    logging.info('Placing OCO-like orders for %s', args.symbol)
    try:
        # Place take-profit order (LIMIT or TAKE_PROFIT_MARK)
        tp_side = 'SELL' if args.side == 'BUY' else 'BUY'
        resp_tp = client.new_order(symbol=args.symbol, side=tp_side, type='TAKE_PROFIT', price=args.tp, stopPrice=args.tp, quantity=None, reduceOnly='true')
        logging.info('TP response: %s', resp_tp)
    except Exception as e:
        logging.exception('TP placement failed: %s', e)
        print('TP placement failed:', e)

    try:
        # Place stop-loss order
        sl_side = 'SELL' if args.side == 'BUY' else 'BUY'
        resp_sl = client.new_order(symbol=args.symbol, side=sl_side, type='STOP', stopPrice=args.sl, quantity=None, reduceOnly='true')
        logging.info('SL response: %s', resp_sl)
    except Exception as e:
        logging.exception('SL placement failed: %s', e)
        print('SL placement failed:', e)

    print('Placed TP and SL (see bot.log for responses). To fully implement OCO behavior you need to monitor user data stream and cancel the opposite order when one fills.')

if __name__ == '__main__':
    main()
