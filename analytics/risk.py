import numpy as np

def sharpe_ratio(returns, risk_free=0.0):
    if len(returns)==0: return 0
    return (np.mean(returns)-risk_free)/np.std(returns)*np.sqrt(252)

def max_drawdown(equity_curve):
    equity_curve = np.array(equity_curve)
    peak = np.maximum.accumulate(equity_curve)
    drawdown = (equity_curve-peak)/peak
    return drawdown.min()

def volatility(returns):
    return np.std(returns)*np.sqrt(252)