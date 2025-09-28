import ccxt
from config import settings

class OrderManager:
    def __init__(self):
        self.exchange = ccxt.binance({
            'apiKey': settings.API_KEY,
            'secret': settings.SECRET_KEY,
            'enableRateLimit': True,
            'options': {'defaultType': 'future'}
        })
        self.markets = self.exchange.load_markets()

    def set_leverage(self, symbol, leverage):
        try:
            response = self.exchange.set_leverage(int(leverage), symbol)
            print(f"✅ Leverage set to {leverage}x for {symbol}")
            return response
        except Exception as e:
            print(f"❌ Error setting leverage for {symbol}: {e}")
            return None

    def place_market_order(self, symbol, side, qty, stop_loss=None, take_profit=None):
        try:
            params = {}
            # Place main market order
            order = self.exchange.create_order(
                symbol=symbol,
                type='market',
                side=side,
                amount=qty,
                params=params
            )
            print(f"✅ Market order placed: {side.upper()} {qty} {symbol}")

            # Place stop-loss order if needed
            if stop_loss:
                try:
                    self.exchange.create_order(
                        symbol=symbol,
                        type='stop_market',  # type: ignore
                        side='sell' if side == 'buy' else 'buy',
                        amount=qty,
                        params={
                            'stopPrice': stop_loss,
                            'reduceOnly': True
                        }
                    )
                    print(f"✅ Stop-loss order placed at {stop_loss}")
                except Exception as e:
                    print(f"❌ Error placing stop-loss: {e}")

            # Place take-profit order if needed
            if take_profit:
                try:
                    self.exchange.create_order(
                        symbol=symbol,
                        type='take_profit_market',  # type: ignore
                        side='sell' if side == 'buy' else 'buy',
                        amount=qty,
                        params={
                            'stopPrice': take_profit,
                            'reduceOnly': True
                        }
                    )
                    print(f"✅ Take-profit order placed at {take_profit}")
                except Exception as e:
                    print(f"❌ Error placing take-profit: {e}")
            return order
        except Exception as e:
            print(f"❌ Error placing market order for {symbol}: {e}")
            return None

    def get_balance(self):
        try:
            balance = self.exchange.fetch_balance()
            return balance['total']
        except Exception as e:
            print(f"❌ Error fetching balance: {e}")
            return {}