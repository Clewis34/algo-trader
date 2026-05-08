from fundamentals import get_fundamental_score, TICKERS
from technicals import get_ma_signal
from sentiment import get_sentiment_score
from strategy import get_signal
import csv
from datetime import datetime

def run():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\nAlgo Trader — Full Market Scan")
    print(f"Timestamp: {timestamp}")
    print(f"Universe: {len(TICKERS)} stocks")
    print("=" * 65)
    print(f"\n{'Ticker':<8} {'Fund':>6} {'Tech':>10} {'Sent':>8} {'Signal':>8}")
    print("-" * 45)

    results = []
    for ticker in TICKERS:
        fund = get_fundamental_score(ticker)
        tech = get_ma_signal(ticker)
        sent = get_sentiment_score(ticker)
        signal = get_signal(ticker)
        print(f"{ticker:<8} {fund:>6} {str(tech):>10} {sent:>8} {signal:>8}")
        results.append({
            'timestamp': timestamp,
            'ticker': ticker,
            'fundamental_score': fund,
            'technical_signal': tech,
            'sentiment_score': sent,
            'signal': signal
        })

    buys = [r for r in results if r['signal'] == 'BUY']
    sells = [r for r in results if r['signal'] == 'SELL']

    print(f"\n{'='*65}")
    print(f"BUY signals:  {len(buys)} — {[r['ticker'] for r in buys]}")
    print(f"SELL signals: {len(sells)} — {[r['ticker'] for r in sells]}")

    filename = f"scan_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(filename, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
    print(f"\nResults saved to {filename}")

if __name__ == "__main__":
    run()