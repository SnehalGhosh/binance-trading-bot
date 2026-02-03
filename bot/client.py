import os
from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv
from bot.logging_config import logger

load_dotenv()

class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_TESTNET_API_KEY")
        api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")
        self.client = Client(api_key, api_secret, testnet=True)
        logger.info("Client initialized.")

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        try:
            params = {
                'symbol': symbol.upper(),
                'side': side.upper(),
                'type': order_type.upper(),
                'quantity': quantity,
            }
            if order_type.upper() == 'LIMIT':
                params.update({'price': price, 'timeInForce': 'GTC'})

            logger.info(f"Request: {params}")
            response = self.client.futures_create_order(**params)
            logger.info(f"Response: {response}")
            return response
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            raise e