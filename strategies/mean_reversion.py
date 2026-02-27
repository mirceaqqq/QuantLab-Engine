from core.events import SignalEvent, MarketEvent

class MeanReversionStrategy:
    def __init__(self, engine, window=20):
        self.engine = engine
        self.window = window
        self.prices = {}

    def on_market_event(self, event):
        if not isinstance(event, MarketEvent):
            return None

        asset = event.asset
        price = (event.bid + event.ask)/2
        self.prices.setdefault(asset, []).append(price)

        if len(self.prices[asset]) < self.window:
            return None

        ma = sum(self.prices[asset][-self.window:])/self.window
        if price < ma*0.995:
            sig = SignalEvent(event.tick, "BUY", asset, price)
            self.engine.put(sig)
            return sig
        elif price > ma*1.005:
            sig = SignalEvent(event.tick, "SELL", asset, price)
            self.engine.put(sig)
            return sig
        return None