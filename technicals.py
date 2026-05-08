import yfinance as yf
from fundamentals import TICKERS

def get_ma_signal(ticker, short_window=50, long_window=200):
    stock = yf.Ticker(ticker)
    df = stock.history(period="2y")

    if df.empty or len(df) < long_window:
        return None

    df['MA_short'] = df['Close'].rolling(window=short_window).mean()
    df['MA_long'] = df['Close'].rolling(window=long_window).mean()
    df = df.dropna()

    latest = df.iloc[-1]
    prev = df.iloc[-2]

    if prev['MA_short'] < prev['MA_long'] and latest['MA_short'] > latest['MA_long']:
        return 'BUY'
    elif prev['MA_short'] > prev['MA_long'] and latest['MA_short'] < latest['MA_long']:
        return 'SELL'
    elif latest['MA_short'] > latest['MA_long']:
        return 'BULLISH'
    else:
        return 'BEARISH'

if __name__ == "__main__":
    for ticker in TICKERS:
        signal = get_ma_signal(ticker)
        print(f"{ticker}: {signal}")