# Algo Trader

A multi-factor algorithmic trading system that combines fundamental 
analysis, technical signals, and news sentiment to generate BUY, 
HOLD, and SELL signals across 40 stocks in 8 sectors.

## How It Works

The system runs three independent layers of analysis on each stock
and only generates a BUY signal when all three align:

1. Fundamental Score >= 6.0 (quality filter)
2. Technical Signal is BULLISH or BUY (timing filter)
3. Sentiment Score >= 0.05 (news filter)

## The Three Layers

### Fundamental Analysis
Scores each stock 1-10 across five weighted factors:
- P/E Ratio vs market (25%)
- EPS Growth (20%)
- Revenue Growth (15%)
- Return on Equity (20%)
- Debt/Equity Ratio (20%)

### Technical Analysis
Uses a 50-day / 200-day moving average crossover system:
- Golden Cross (50 crosses above 200) = BUY signal
- Death Cross (50 crosses below 200) = SELL signal
- 5