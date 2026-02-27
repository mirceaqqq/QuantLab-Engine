from core.events import SignalEvent, OrderEvent, FillEvent  

class SimulatedBroker:
    def __init__(self, engine, transaction_cost_bps=1, impact_coeff=0.01):
        self.engine = engine
        self.transaction_cost_bps = transaction_cost_bps
        self.impact_coeff = impact_coeff

    def on_market_event(self, event):
        if isinstance(event, SignalEvent):
            order_type = event.signal_type
            order = OrderEvent(event.asset, order_type, quantity=10, price=event.price)
            self.execute_order(order)

    def execute_order(self, order):
        fill_price = order.price * (1 + self.impact_coeff if order.order_type=="BUY" else 1 - self.impact_coeff)
        fill_price *= 1 + self.transaction_cost_bps/10000
        fill = FillEvent(order.asset, order.quantity, fill_price, order.order_type)
        self.engine.put(fill)