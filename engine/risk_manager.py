class RiskManager:
    def __init__(self, capital_per_trade_pct=5, leverage=5, stop_loss_pct=3, take_profit_pct=8):
        """
        capital_per_trade_pct: % of total USDT to use per trade (e.g., 5)
        leverage: leverage to use (e.g., 5)
        stop_loss_pct: stop-loss % from entry (e.g., 3)
        take_profit_pct: take-profit % from entry (e.g., 8)
        """
        self.capital_per_trade_pct = capital_per_trade_pct
        self.leverage = leverage
        self.stop_loss_pct = stop_loss_pct
        self.take_profit_pct = take_profit_pct

    def calculate(self, symbol, balance, price):
        
        usdt_balance = float(balance.get('USDT', 0))
        capital = usdt_balance * (self.capital_per_trade_pct / 100)
        qty = (capital * self.leverage) / price
        stop_loss = price * (1 - self.stop_loss_pct / 100)
        take_profit = price * (1 + self.take_profit_pct / 100)
        return qty, self.leverage, stop_loss, take_profit
