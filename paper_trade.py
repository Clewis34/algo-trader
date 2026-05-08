import time
import yfinance as yf
from datetime import datetime
from fundamentals import get_fundamental_score, TICKERS
from technicals import get_ma_signal
from sentiment import get_sentiment_score
from strategy import get_signal

def paper_trade(interval_minutes=60):
    portfolio = {}
    cash = 100000
    print(f"\nPaper Trading Started — ${cash:,} initial capital")
    print(f"Scanning {len(TICKERS)} stocks every {interval_minutes} minutes")
    print("=" * 60)

    while True:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\n[{timestamp}] Running scan...")

        for ticker in TICKERS:
            signal = get_signal(ticker)
            stock = yf.Ticker(ticker)
            price = stock.history(period="1d")['Close'].iloc[-1]

            if signal == 'BUY' and ticker not in portfolio and cash >= price:
                shares = int(cash * 0.05 // price)
                if shares > 0:
                    cost = shares * price
                    cash -= cost
                    portfolio[ticker] = {'shares': shares, 'buy_price': price}
                    print(f"  BUY  {ticker}: {shares} shares @ ${price:.2f} | Cost: ${cost:.2f}")

            elif signal == 'SELL' and ticker in portfolio:
                shares = portfolio[ticker]['shares']
                buy_price = portfolio[ticker]['buy_price']
                proceeds = shares * price
                pnl = proceeds - (shares * buy_price)
                cash += proceeds
                del portfolio[ticker]
                print(f"  SELL {ticker}: {shares} shares @ ${price:.2f} | P&L: ${pnl:.2f}")

        portfolio_value = sum(
            yf.Ticker(t).history(period="1d")['Close'].iloc[-1] * v['shares']
            for t, v in portfolio.items()
        ) if portfolio else 0

        total_value = cash + portfolio_value
        print(f"\n  Cash: ${cash:,.2f} | Portfolio: ${portfolio_value:,.2f} | Total: ${total_value:,.2f}")
        print(f"  Positions: {list(portfolio.keys())}")
        print(f"\nNext scan in {interval_minutes} minutes...")
        time.sleep(interval_minutes * 60)

if __name__ == "__main__":
    paper_trade(interval_minutes=60)