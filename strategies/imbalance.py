from core.events import SignalEvent, MarketEvent

class ImbalanceStrategy:
    def __init__(self, engine, threshold=0.6):
        self.engine = engine
        self.threshold = threshold

    def on_market_event(self, event):
        if not isinstance(event, MarketEvent):
            return None

        imbalance = (event.bid_size - event.ask_size)/(event.bid_size + event.ask_size)
        price = (event.bid + event.ask)/2

        if imbalance > self.threshold:
            sig = SignalEvent(event.tick, "BUY", event.asset, price)
            self.engine.put(sig)
            return sig
        elif imbalance < -self.threshold:
            sig = SignalEvent(event.tick, "SELL", event.asset, price)
            self.engine.put(sig)
            return sig
        return None