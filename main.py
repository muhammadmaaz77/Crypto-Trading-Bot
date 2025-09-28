import os
import pandas as pd
from engine.data_handler import DataHandler
from engine.data_saver import save_ohlcv_to_csv
from engine.order_manager import OrderManager
from engine.strategy_engine import StrategyEngine
from engine.risk_manager import RiskManager
import datetime

def estimate_liquidation_price(entry_price, leverage, side):
    if side == 'buy':
        return entry_price * (1 - 1 / leverage)
    else:
        return entry_price * (1 + 1 / leverage)

def main():
    print("🚀 Starting Crypto Trading Bot...\n")
    print("1. Fetch and save historical data")
    print("2. Run strategy on existing data (with future prediction)")
    choice = input("Select an option (1 or 2): ").strip()

    if choice == '1':
        symbol = input("Enter coin symbol to fetch and save (e.g., BTC/USDT): ")
        data_handler = DataHandler()
        ohlcv = data_handler.fetch_ohlcv(symbol)
        if ohlcv:
            save_ohlcv_to_csv(symbol, ohlcv)
            print(f"✅ Data for {symbol} saved!")
        else:
            print(f"❌ Could not fetch data for {symbol}.")
        return

    elif choice == '2':
        symbol = input("Enter coin symbol (e.g., BTC/USDT): ")
        symbol_filename = symbol.replace('/', '')
        csv_path = os.path.join("data", "historical", f"{symbol_filename}.csv")

        if not os.path.exists(csv_path):
            print(f"❌ No historical data found for {symbol}. Please fetch and save it first.")
            return

        # Ask user for prediction window
        try:
            minutes_ahead = int(input("How many minutes ahead do you want to analyze? (e.g., 5): ").strip())
        except ValueError:
            print("❌ Invalid input for minutes. Please enter a number.")
            return

        # Load historical data
        df = pd.read_csv(csv_path)

        # Simulate the next X minutes by duplicating the last row and updating the timestamp
        last_row = df.iloc[-1].copy()
        last_time = pd.to_datetime(last_row['timestamp']) if 'timestamp' in last_row else datetime.datetime.now()
        future_time = last_time + pd.Timedelta(minutes=minutes_ahead)
        last_row['timestamp'] = future_time
        # Use pd.concat instead of deprecated append
        last_row_df = pd.DataFrame([last_row])
        df_future = pd.concat([df, last_row_df], ignore_index=True)

        # Fetch order book
        data_handler = DataHandler()
        order_book = data_handler.fetch_order_book(symbol)

        # Run strategy engine with order book on the simulated future data
        strategy = StrategyEngine(df_future, order_book=order_book)
        signal = strategy.generate_signal()

        print(f"\n✅ Strategy Signal for {symbol} (in {minutes_ahead} minutes):")
        print(f"📢 Recommended Action: {signal}")

        # Check and display balance
        order_manager = OrderManager()
        balance = order_manager.get_balance()
        if balance:
            print("\n💰 Current Account Balance:")
            for asset, amount in balance.items():
                try:
                    if float(str(amount)) > 0:  # type: ignore
                        print(f"{asset}: {amount}")
                except (ValueError, TypeError):
                    continue

        if signal in ["BUY", "SELL"]:
            risk_manager = RiskManager()
            price = df_future['close'].iloc[-1]
            qty, leverage, sl, tp = risk_manager.calculate(symbol, balance, price)
            min_qty = 0.001 if symbol.upper() == 'BTC/USDT' else 0.01
            side = 'buy' if signal == 'BUY' else 'sell'
            liquidation_price = estimate_liquidation_price(price, leverage, side)
            margin_ratio = 1 / leverage
            print("\n--- Trade Recommendation ---")
            print(f"Leverage: {leverage}x")
            print(f"Position Size (qty): {qty}")
            print(f"Stop-Loss: {sl}")
            print(f"Take-Profit: {tp}")
            print(f"Estimated Liquidation Price: {liquidation_price}")
            print(f"Estimated Margin Ratio: {margin_ratio:.4f}")
            print("(No trade has been placed)")
        else:
            print(f"\nNo trade recommended for {symbol} in the next {minutes_ahead} minutes (signal was: {signal})")

    else:
        print("❌ Invalid option. Please select 1 or 2.")

if __name__ == "__main__":
    main()
