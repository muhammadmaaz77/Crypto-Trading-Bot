import pandas as pd
from ta.momentum import RSIIndicator
from ta.trend import EMAIndicator

class SignalGenerator:
    """Generates trading signals from OHLCV data using RSI and EMA indicators."""
    def generate_signal(self, ohlcv):
        # Ensure ohlcv is a list of lists/tuples with 6 elements each
        if not ohlcv or not all(len(row) == 6 for row in ohlcv):
            raise ValueError("ohlcv must be a list of [timestamp, open, high, low, close, volume]")
        df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])  # type: ignore
        df['close'] = pd.to_numeric(df['close'], errors='coerce')
        df['rsi'] = RSIIndicator(close=df['close']).rsi()  # type: ignore
        df['ema20'] = EMAIndicator(close=df['close'], window=20).ema_indicator()  # type: ignore
        return df[['timestamp', 'close', 'rsi', 'ema20']]
