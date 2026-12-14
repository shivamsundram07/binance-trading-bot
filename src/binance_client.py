import time, hmac, hashlib, requests, urllib.parse, logging

logger = logging.getLogger(__name__)

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str, base_url: str = 'https://fapi.binance.com'):
        self.api_key = api_key
        self.api_secret = api_secret.encode('utf-8')
        self.base_url = base_url.rstrip('/')

    def _sign(self, data: dict):
        query = urllib.parse.urlencode(data)
        signature = hmac.new(self.api_secret, query.encode('utf-8'), hashlib.sha256).hexdigest()
        return query + '&signature=' + signature

    def _headers(self):
        return {'X-MBX-APIKEY': self.api_key, 'Content-Type': 'application/x-www-form-urlencoded'}

    def _post(self, path: str, params: dict):
        params['timestamp'] = int(time.time() * 1000)
        signed = self._sign(params)
        url = f"{self.base_url}{path}?{signed}"
        logger.debug('POST %s', url)
        r = requests.post(url, headers=self._headers(), timeout=30)
        r.raise_for_status()
        return r.json()

    def _get(self, path: str, params: dict = None):
        if params is None:
            params = {}
        params['timestamp'] = int(time.time() * 1000)
        signed = self._sign(params)
        url = f"{self.base_url}{path}?{signed}"
        logger.debug('GET %s', url)
        r = requests.get(url, headers=self._headers(), timeout=30)
        r.raise_for_status()
        return r.json()

    def new_order(self, symbol, side, type, quantity=None, price=None, **kwargs):
        path = '/fapi/v1/order'
        params = {'symbol': symbol, 'side': side, 'type': type}
        if quantity is not None:
            params['quantity'] = quantity
        if price is not None:
            params['price'] = price
        params.update(kwargs)
        return self._post(path, params)

    def cancel_order(self, symbol, orderId=None, origClientOrderId=None):
        path = '/fapi/v1/order'
        params = {'symbol': symbol}
        if orderId:
            params['orderId'] = orderId
        if origClientOrderId:
            params['origClientOrderId'] = origClientOrderId
        return self._delete(path, params)

    def _delete(self, path: str, params: dict):
        params['timestamp'] = int(time.time() * 1000)
        signed = self._sign(params)
        url = f"{self.base_url}{path}?{signed}"
        logger.debug('DELETE %s', url)
        r = requests.delete(url, headers=self._headers(), timeout=30)
        r.raise_for_status()
        return r.json()
