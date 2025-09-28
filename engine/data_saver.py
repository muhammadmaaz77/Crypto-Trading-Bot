import os
import pandas as pd

def save_ohlcv_to_csv(symbol, ohlcv, directory="data/historical"):
    # Ensure ohlcv is a list of lists/tuples with 6 elements each
    if not ohlcv or not all(isinstance(row, (list, tuple)) and len(row) == 6 for row in ohlcv):
        raise ValueError("ohlcv must be a list of [timestamp, open, high, low, close, volume] for each row.")
    # Remove slash for filename (BTC/USDT → BTCUSDT)
    filename = f"{symbol.replace('/', '')}.csv"
    path = os.path.join(directory, filename)
    os.makedirs(directory, exist_ok=True)
    # Create DataFrame
    df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])  # type: ignore
    # Convert timestamp to readable datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    df.to_csv(path, index=False)
    print(f"✅ Saved to {path}")
