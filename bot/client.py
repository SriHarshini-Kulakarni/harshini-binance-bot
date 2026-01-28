from binance.client import Client
import logging
import time

class BinanceFuturesClient:
    def __init__(self, api_key, api_secret):
        self.client = Client(
            api_key=api_key,
            api_secret=api_secret,
            testnet=True
        )

        # Futures Testnet URL
        self.client.FUTURES_URL = "https://testnet.binancefuture.com"

        # ✅ CORRECT timestamp sync (THIS IS THE KEY FIX)
        server_time = self.client.get_server_time()
        self.client.timestamp_offset = server_time['serverTime'] - int(time.time() * 1000)

        logging.info("Binance Futures Testnet client initialized")

    def create_order(self, **kwargs):
        try:
            logging.info(f"Order request: {kwargs}")
            response = self.client.futures_create_order(**kwargs)
            logging.info(f"Order response: {response}")
            return response
        except Exception as e:
            logging.error(f"API Error: {e}")
            raise
