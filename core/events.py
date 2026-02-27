class MarketEvent:
    def __init__(self, tick, asset, bid, ask, bid_size, ask_size, timestamp):
        self.tick = tick
        self.asset = asset
        self.bid = bid
        self.ask = ask
        self.bid_size = bid_size
        self.ask_size = ask_size
        self.timestamp = timestamp

class SignalEvent:
    def __init__(self, tick, signal_type, asset, price):
        self.tick = tick
        self.signal_type = signal_type
        self.asset = asset
        self.price = price

class OrderEvent:
    def __init__(self, asset, order_type, quantity, price=None):
        self.asset = asset
        self.order_type = order_type
        self.quantity = quantity
        self.price = price

class FillEvent:
    def __init__(self, asset, quantity, price, side):
        self.asset = asset
        self.quantity = quantity
        self.price = price
        self.side = side