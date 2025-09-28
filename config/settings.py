import os

# ✅ Load API Keys from PowerShell environment variables
API_KEY = os.getenv('_API_KEY')
SECRET_KEY = os.getenv('_SECRET_KEY')

# For development/testing - you can set these directly (NOT recommended for production)
if not API_KEY:
    API_KEY = "your_binance_api_key_here"  # Replace with your actual API key
if not SECRET_KEY:
    SECRET_KEY = "your_binance_secret_key_here"  # Replace with your actual secret key

if not API_KEY or not SECRET_KEY or API_KEY == "your_binance_api_key_here":
    print("⚠️  WARNING: Using dummy API keys. Replace with real keys in config/settings.py")
    print("   Or set environment variables: $env:_API_KEY and $env:_SECRET_KEY")
    API_KEY = "dummy_api_key"
    SECRET_KEY = "dummy_secret_key"

# ✅ List of coins to support
COIN_LIST = [
    'BTC/USDT', 'ETH/USDT', 'BNB/USDT', 'SOL/USDT', 'XRP/USDT',
    'ADA/USDT', 'DOGE/USDT', 'DOT/USDT', 'AVAX/USDT', 'LINK/USDT',
    'MATIC/USDT', 'SHIB/USDT', 'UNI/USDT', 'ATOM/USDT', 'TON/USDT',
    'FET/USDT', 'RNDR/USDT', 'AR/USDT', 'INJ/USDT', 'PEPE/USDT',
    'SUI/USDT', 'SEI/USDT', 'JUP/USDT'
]
