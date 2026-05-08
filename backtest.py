import yfinance as yf
import pandas as pd
from fundamentals import get_fundamental_score
from sentiment import get_sentiment_score

def backtest(ticker, short_window=50, long_window=200, initial_cash=10000):
    stock = yf.Ticker(ticker)
    df = stock.history(period="2y")

    if df.empty or len(df) < long_window:
        return None

    df['MA_short'] = df['Close'].rolling(window=short_window).mean()
    df['MA_long'] = df['Close'].rolling(window=long_window).mean()
    df = df.dropna()

    cash = initial_cash
    shares = 0
    trades = []

    for i in range(1, len(df)):
        prev = df.iloc[i-1]
        curr = df.iloc[i]
        price = curr['Close']

        if prev['MA_short'] < prev['MA_long'] and curr['MA_short'] > curr['MA_long']:
            if cash > price:
                shares = cash // price
                cash -= shares * price
                trades.append({'date': curr.name, 'action': 'BUY', 'price': price, 'shares': shares})

        elif prev['MA_short'] > prev['MA_long'] and curr['MA_short'] < curr['MA_long']:
            if shares > 0:
                cash += shares * price
                trades.append({'date': curr.name, 'action': 'SELL', 'price': price, 'shares': shares})
                shares = 0

    final_value = cash + shares * df.iloc[-1]['Close']
    total_return = ((final_value - initial_cash) / initial_cash) * 100

    return {
        'ticker': ticker,
        'initial': initial_cash,
        'final': round(final_value, 2),
        'return_pct': round(total_return, 2),
        'trades': len(trades)
    }

if __name__ == "__main__":
    from fundamentals import TICKERS
    print(f"\n{'Ticker':<8} {'Start':>10} {'End':>10} {'Return%':>10} {'Trades':>8}")
    print("-" * 50)
    for ticker in TICKERS:
        result = backtest(ticker)
        if result:
            print(f"{result['ticker']:<8} ${result['initial']:>9} ${result['final']:>9} {result['return_pct']:>9}% {result['trades']:>8}")