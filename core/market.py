import numpy as np, datetime
from .events import MarketEvent

class SimulatedMarket:
    def __init__(self, engine, assets=["AAPL","MSFT","GOOG"], n_ticks=5000):
        self.engine = engine
        self.assets = assets
        self.n_ticks = n_ticks
        self.current_tick = 0
        self.prices = {a: 100.0 for a in assets}

    def stream(self):
        if self.current_tick >= self.n_ticks:
            return
        for asset in self.assets:
            spread = np.random.uniform(0.01,0.05)
            price_change = np.random.normal(0,0.02)
            self.prices[asset] += price_change
            bid = self.prices[asset] - spread/2
            ask = self.prices[asset] + spread/2
            event = MarketEvent(
                tick=self.current_tick,
                asset=asset,
                bid=bid,
                ask=ask,
                bid_size=np.random.randint(1,10),
                ask_size=np.random.randint(1,10),
                timestamp=datetime.datetime.now()
            )
            self.engine.put(event)
        self.current_tick += 1