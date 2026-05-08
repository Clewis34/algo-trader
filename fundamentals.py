import yfinance as yf

TICKERS = [
    # Energy
    "XOM", "CVX", "COP", "EOG", "SLB",
    # Technology
    "AAPL", "MSFT", "NVDA", "GOOGL", "META",
    # Financials
    "JPM", "BAC", "GS", "MS", "BLK",
    # Healthcare
    "JNJ", "UNH", "PFE", "ABBV", "MRK",
    # Industrials
    "CAT", "DE", "HON", "UPS", "GE",
    # Consumer
    "AMZN", "TSLA", "HD", "NKE", "MCD",
    # Materials
    "LIN", "APD", "NEM", "FCX", "DOW",
    # Utilities
    "NEE", "DUK", "SO", "AEP", "EXC"
]

def get_fundamental_score(ticker):
    stock = yf.Ticker(ticker)
    info = stock.info

    pe = info.get('trailingPE', None)
    eps_growth = info.get('earningsGrowth', None)
    rev_growth = info.get('revenueGrowth', None)
    roe = info.get('returnOnEquity', None)
    de = info.get('debtToEquity', None)

    def score_pe(v):
        if v is None: return 5
        if v < 10: return 10
        elif v < 15: return 8
        elif v < 20: return 6
        elif v < 25: return 4
        else: return 2

    def score_growth(v):
        if v is None: return 5
        v = v * 100
        if v > 20: return 10
        elif v > 10: return 8
        elif v > 0: return 6
        elif v > -10: return 4
        else: return 2

    def score_roe(v):
        if v is None: return 5
        v = v * 100
        if v > 20: return 10
        elif v > 15: return 8
        elif v > 10: return 6
        elif v > 5: return 4
        else: return 2

    def score_de(v):
        if v is None: return 5
        if v < 30: return 10
        elif v < 60: return 8
        elif v < 100: return 6
        elif v < 150: return 4
        else: return 2

    score = (
        score_pe(pe) * 0.25 +
        score_growth(eps_growth) * 0.20 +
        score_growth(rev_growth) * 0.15 +
        score_roe(roe) * 0.20 +
        score_de(de) * 0.20
    )

    return round(score, 2)

if __name__ == "__main__":
    for ticker in TICKERS:
        score = get_fundamental_score(ticker)
        print(f"{ticker}: {score}")