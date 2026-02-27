from core.events import SignalEvent, MarketEvent

class MomentumStrategy:
    def __init__(self, engine, window=5, threshold=0.05):
        self.engine = engine
        self.window = window
        self.threshold = threshold
        self.prices = {}

    def on_market_event(self, event):
        if not isinstance(event, MarketEvent):
            return None

        asset = event.asset
        price = (event.bid + event.ask)/2
        self.prices.setdefault(asset, []).append(price)

        if len(self.prices[asset]) < self.window:
            return None

        momentum = price - self.prices[asset][-self.window]

        if momentum > self.threshold:
            sig = SignalEvent(event.tick, "BUY", asset, price)
            self.engine.put(sig)
            return sig
        elif momentum < -self.threshold:
            sig = SignalEvent(event.tick, "SELL", asset, price)
            self.engine.put(sig)
            return sig
        return None