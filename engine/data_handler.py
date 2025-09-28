import ccxt
from config import settings

class DataHandler:
    def __init__(self):
        # Use public endpoints - no API keys needed for market data
        self.exchange = ccxt.binance({
            'enableRateLimit': True
        })

    def fetch_ohlcv_for_all(self, timeframe='1h', limit=100):
        results = {}
        for symbol in settings.COIN_LIST:
            try:
                print(f"🔄 Fetching OHLCV for {symbol}")
                ohlcv = self.exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
                results[symbol] = ohlcv
            except Exception as e:
                print(f"❌ Failed to fetch {symbol}: {str(e)}")
        return results

    def fetch_ohlcv(self, symbol, timeframe='1h', limit=100):
        try:
            print(f"🔄 Fetching OHLCV for {symbol}")
            return self.exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
        except Exception as e:
            print(f"❌ Failed to fetch {symbol}: {str(e)}")
            return []

    def fetch_order_book(self, symbol, limit=20):
        try:
            print(f"📘 Fetching order book for {symbol}")
            return self.exchange.fetch_order_book(symbol, limit=limit)
        except Exception as e:
            print(f"❌ Failed to fetch order book for {symbol}: {str(e)}")
            return {'bids': [], 'asks': []}
