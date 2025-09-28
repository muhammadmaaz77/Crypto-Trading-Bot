# engine/indicator_utils.py

import pandas as pd
from ta.momentum import RSIIndicator, StochasticOscillator
from ta.trend import EMAIndicator, MACD, SMAIndicator, IchimokuIndicator
from ta.volatility import BollingerBands
from ta.volume import OnBalanceVolumeIndicator

def add_indicators(df):
    df = df.copy()
    # Ensure all relevant columns are numeric
    df['close'] = pd.to_numeric(df['close'], errors='coerce')
    df['high'] = pd.to_numeric(df['high'], errors='coerce')
    df['low'] = pd.to_numeric(df['low'], errors='coerce')
    df['volume'] = pd.to_numeric(df['volume'], errors='coerce')
    # RSI
    df['rsi'] = RSIIndicator(df['close'], window=14).rsi()
    # EMA 20
    df['ema20'] = EMAIndicator(df['close'], window=20).ema_indicator()
    # SMA 50
    df['sma50'] = SMAIndicator(df['close'], window=50).sma_indicator()
    # MACD diff
    df['macd'] = MACD(df['close']).macd_diff()
    # Bollinger Bands
    bb = BollingerBands(df['close'], window=20, window_dev=2)
    df['boll_upper'] = bb.bollinger_hband()
    df['boll_lower'] = bb.bollinger_lband()
    # Stochastic Oscillator
    stoch = StochasticOscillator(df['high'], df['low'], df['close'])
    df['stoch_k'] = stoch.stoch()
    df['stoch_d'] = stoch.stoch_signal()
    # OBV
    df['obv'] = OnBalanceVolumeIndicator(df['close'], df['volume']).on_balance_volume()
    # Ichimoku Cloud (tenkan-sen, kijun-sen, senkou span A/B)
    ichimoku = IchimokuIndicator(df['high'], df['low'])
    df['ichimoku_a'] = ichimoku.ichimoku_a()
    df['ichimoku_b'] = ichimoku.ichimoku_b()
    df['tenkan_sen'] = ichimoku.ichimoku_conversion_line()
    df['kijun_sen'] = ichimoku.ichimoku_base_line()
    # Fill NaN values for safety
    df.bfill(inplace=True)
    return df
