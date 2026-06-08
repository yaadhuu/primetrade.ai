
from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv

from bot.exceptions import BinanceClientError

import os

load_dotenv()


class BinanceFuturesClient:

    def __init__(self):

        self.client = Client(
            api_key=os.getenv("BINANCE_API_KEY"),
            api_secret=os.getenv("BINANCE_API_SECRET"),
            testnet=True
        )

    def ping(self):
        return self.client.ping()

    def get_server_time(self):
        return self.client.get_server_time()

    def get_symbol_info(self, symbol: str):

        exchange_info = self.client.futures_exchange_info()

        for item in exchange_info["symbols"]:
            if item["symbol"] == symbol:
                return item

        return None

    def get_order_status(
        self,
        symbol: str,
        order_id: int
    ):
        return self.client.futures_get_order(
            symbol=symbol,
            orderId=order_id
        )

    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ):
        try:
            return self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        except BinanceAPIException as e:
            raise BinanceClientError(str(e))

    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float
    ):
        try:
            return self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        except BinanceAPIException as e:
            raise BinanceClientError(str(e))

    def place_stop_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        stop_price: float
    ):
        try:
            return self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )

        except BinanceAPIException as e:
            raise BinanceClientError(str(e))

