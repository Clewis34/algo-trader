from fundamentals import get_fundamental_score, TICKERS
from technicals import get_ma_signal
from sentiment import get_sentiment_score

def get_signal(ticker):
    fund_score = get_fundamental_score(ticker)
    tech_signal = get_ma_signal(ticker)
    sent_score = get_sentiment_score(ticker)

    if fund_score >= 6.0 and tech_signal in ['BUY', 'BULLISH'] and sent_score >= 0.05:
        return 'BUY'
    elif fund_score < 4.0 or tech_signal in ['SELL', 'BEARISH'] and sent_score < -0.05:
        return 'SELL'
    else:
        return 'HOLD'

if __name__ == "__main__":
    print(f"\n{'Ticker':<8} {'Fund':>6} {'Tech':>10} {'Sent':>8} {'Signal':>8}")
    print("-" * 45)
    for ticker in TICKERS:
        fund = get_fundamental_score(ticker)
        tech = get_ma_signal(ticker)
        sent = get_sentiment_score(ticker)
        signal = get_signal(ticker)
        print(f"{ticker:<8} {fund:>6} {str(tech):>10} {sent:>8} {signal:>8}")