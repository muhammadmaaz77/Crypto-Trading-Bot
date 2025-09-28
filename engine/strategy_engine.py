from engine.indicator_utils import add_indicators
import pandas as pd

class StrategyEngine:
    def __init__(self, data, order_book=None):
        self.data = add_indicators(data)
        self.order_book = order_book

    def summarize_order_book(self):
        if not self.order_book or not self.order_book['bids'] or not self.order_book['asks']:
            return {'spread': None, 'bid_vol': 0, 'ask_vol': 0, 'imbalance': 0}
        top_bid = self.order_book['bids'][0][0]
        top_ask = self.order_book['asks'][0][0]
        spread = top_ask - top_bid
        bid_vol = sum([bid[1] for bid in self.order_book['bids'][:5]])
        ask_vol = sum([ask[1] for ask in self.order_book['asks'][:5]])
        imbalance = (bid_vol - ask_vol) / (bid_vol + ask_vol + 1e-9)
        return {'spread': spread, 'bid_vol': bid_vol, 'ask_vol': ask_vol, 'imbalance': imbalance}

    def generate_signal(self):
        last = self.data.iloc[-1]
        bullish = 0
        bearish = 0
        details = []
        # RSI
        if last['rsi'] < 40:
            bullish += 1
            details.append(f"RSI {last['rsi']:.1f} (bullish)")
        elif last['rsi'] > 60:
            bearish += 1
            details.append(f"RSI {last['rsi']:.1f} (bearish)")
        # MACD
        if last['macd'] > 0:
            bullish += 1
            details.append(f"MACD {last['macd']:.3f} (bullish)")
        elif last['macd'] < 0:
            bearish += 1
            details.append(f"MACD {last['macd']:.3f} (bearish)")
        # Bollinger Bands
        if last['close'] < last['boll_lower']:
            bullish += 1
            details.append("Price below lower Bollinger Band (bullish)")
        elif last['close'] > last['boll_upper']:
            bearish += 1
            details.append("Price above upper Bollinger Band (bearish)")
        # EMA/SMA
        if last['close'] > last['ema20'] and last['close'] > last['sma50']:
            bullish += 1
            details.append("Price above EMA20 & SMA50 (bullish)")
        elif last['close'] < last['ema20'] and last['close'] < last['sma50']:
            bearish += 1
            details.append("Price below EMA20 & SMA50 (bearish)")
        # Stochastic Oscillator
        if last['stoch_k'] < 20 and last['stoch_d'] < 20:
            bullish += 1
            details.append(f"Stochastic K/D < 20 (bullish)")
        elif last['stoch_k'] > 80 and last['stoch_d'] > 80:
            bearish += 1
            details.append(f"Stochastic K/D > 80 (bearish)")
        # OBV
        if last['obv'] > self.data['obv'].iloc[-10]:
            bullish += 1
            details.append("OBV rising (bullish)")
        elif last['obv'] < self.data['obv'].iloc[-10]:
            bearish += 1
            details.append("OBV falling (bearish)")
        # Ichimoku
        if last['close'] > last['ichimoku_a'] and last['close'] > last['ichimoku_b']:
            bullish += 1
            details.append("Price above Ichimoku cloud (bullish)")
        elif last['close'] < last['ichimoku_a'] and last['close'] < last['ichimoku_b']:
            bearish += 1
            details.append("Price below Ichimoku cloud (bearish)")
        # Order Book
        ob_summary = self.summarize_order_book()
        if ob_summary['imbalance'] > 0.2:
            bullish += 1
            details.append(f"Order book imbalance {ob_summary['imbalance']:.2f} (bullish)")
        elif ob_summary['imbalance'] < -0.2:
            bearish += 1
            details.append(f"Order book imbalance {ob_summary['imbalance']:.2f} (bearish)")
        # Print all indicator values and order book summary
        print("\n--- Indicator & Order Book Details ---")
        for d in details:
            print("-", d)
        print(f"Order Book: spread={ob_summary['spread']}, bid_vol={ob_summary['bid_vol']}, ask_vol={ob_summary['ask_vol']}, imbalance={ob_summary['imbalance']:.2f}")
        print("--------------------------------------\n")
        # Majority vote
        if bullish > bearish:
            return "BUY"
        elif bearish > bullish:
            return "SELL"
        else:
            return "HOLD"
