import time, csv, matplotlib.pyplot as plt
from core.engine import EventEngine
from core.market import SimulatedMarket
from core.broker import SimulatedBroker
from core.portfolio import Portfolio
from strategies.imbalance import ImbalanceStrategy
from strategies.mean_reversion import MeanReversionStrategy
from strategies.momentum import MomentumStrategy
from analytics.risk import sharpe_ratio, max_drawdown, volatility

engine = EventEngine()
portfolio = Portfolio(initial_cash=500000)
broker = SimulatedBroker(engine)

market = SimulatedMarket(engine, assets=["AAPL","MSFT","GOOG"], n_ticks=5000)

strategies = [
    ImbalanceStrategy(engine, threshold=0.6),
    MeanReversionStrategy(engine, window=20),
    MomentumStrategy(engine, window=5)
]

signals = []

for _ in range(market.n_ticks):
    market.stream()
    while not engine.empty():
        event = engine.get()
        if event is None:
            break

        for strat in strategies:
            sig = strat.on_market_event(event)
            if sig:
                signals.append(sig)

        broker.on_market_event(event)
        portfolio.on_market_event(event)
        if event.__class__.__name__=="FillEvent":
            portfolio.on_fill_event(event)

    time.sleep(0.0001)  

print("Equity final:", portfolio.equity_curve[-1])
print("Sharpe:", sharpe_ratio(portfolio.returns))
print("Max Drawdown:", max_drawdown(portfolio.equity_curve))
print("Volatility:", volatility(portfolio.returns))

import os
os.makedirs("output", exist_ok=True)
with open("output/equity_curve.csv","w",newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Tick","Equity"])
    for i,val in enumerate(portfolio.equity_curve):
        writer.writerow([i,val])

with open("output/signals.csv","w",newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Tick","Signal","Asset","Price"])
    for sig in signals:
        writer.writerow([sig.tick, sig.signal_type, sig.asset, sig.price])


plt.figure(figsize=(12,6))
plt.plot(portfolio.equity_curve,label="Equity Curve")
for sig in signals:
    color='green' if sig.signal_type=="BUY" else 'red'
    plt.scatter(sig.tick, portfolio.equity_curve[sig.tick], color=color, marker='^' if sig.signal_type=="BUY" else 'v')
plt.title("Equity Curve + Signals")
plt.xlabel("Tick")
plt.ylabel("Equity")
plt.legend()
plt.show()