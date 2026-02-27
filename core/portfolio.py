from core.events import MarketEvent, FillEvent

class Portfolio:
    def __init__(self, initial_cash=100000):
        self.cash = initial_cash
        self.positions = {} 
        self.equity_curve = []
        self.realized_pnl = 0
        self.unrealized_pnl = 0
        self.returns = []

    def on_market_event(self, event):
        if not isinstance(event, MarketEvent):
            return

        equity = self.cash
        for asset, qty in self.positions.items():
            mid_price = (event.bid + event.ask)/2
            equity += qty * mid_price
        self.equity_curve.append(equity)

        if len(self.equity_curve) > 1:
            self.returns.append((self.equity_curve[-1] - self.equity_curve[-2])/self.equity_curve[-2])

    def on_fill_event(self, fill):
        if not isinstance(fill, FillEvent):
            return

        cost = fill.price * fill.quantity
        if fill.side=="BUY":
            self.cash -= cost
            self.positions[fill.asset] = self.positions.get(fill.asset,0) + fill.quantity
        elif fill.side=="SELL":
            self.cash += cost
            self.positions[fill.asset] = self.positions.get(fill.asset,0) - fill.quantity
        self.realized_pnl += 0 