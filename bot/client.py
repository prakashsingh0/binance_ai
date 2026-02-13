import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode


class BinanceFuturesClient:
    BASE_URL = "https://testnet.binancefuture.com"

    def __init__(self, api_key: str, api_secret: str, logger):
        self.api_key = api_key
        self.api_secret = api_secret
        self.logger = logger

    def _sign(self, params: dict) -> dict:
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode(), query_string.encode(), hashlib.sha256
        ).hexdigest()

        params["signature"] = signature
        return params

    def _headers(self):
        return {"X-MBX-APIKEY": self.api_key}

    def place_order(self, symbol, side, order_type, quantity, price=None):
        endpoint = "/fapi/v1/order"
        url = self.BASE_URL + endpoint
        
        params = {
            'symbol':symbol,
            'side':side,
            'type':order_type,
            'quantity':quantity,
            'timestamp': int(time.time()*1000)
        }

        if order_type == 'LIMIT':
            params['price'] = price
            params['timeInForce'] = 'GTC'

        signed_params = self._sign(params)

        try:
            self.logger.info(f'REQUEST: {signed_params}')
            response = requests.post(
                url,
                headers=self._headers(),
                params=signed_params,
                timeout=10
            )

            response.raise_for_status()
            data = response.json()

            self.logger.info(f'RESPONSE: {data}')
            return data
        
        except requests.exceptions.RequestException as e:
            self.logger.error(f'Network/api error: {str(e)}')
            raise