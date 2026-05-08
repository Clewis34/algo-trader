import requests
import os
from dotenv import load_dotenv
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import yfinance as yf
from fundamentals import TICKERS

load_dotenv()
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

analyzer = SentimentIntensityAnalyzer()

def get_newsapi_headlines(ticker):
    url = f"https://newsapi.org/v2/everything?q={ticker}&language=en&pageSize=10&apiKey={NEWS_API_KEY}"
    try:
        response = requests.get(url)
        data = response.json()
        if data.get('status') == 'ok':
            return [article['title'] for article in data['articles']]
    except:
        pass
    return []

def get_yfinance_headlines(ticker):
    try:
        stock = yf.Ticker(ticker)
        news = stock.news
        return [item['content']['title'] for item in news if 'content' in item]
    except:
        pass
    return []

def get_sentiment_score(ticker):
    headlines = get_newsapi_headlines(ticker) + get_yfinance_headlines(ticker)

    if not headlines:
        return 0.0

    scores = []
    for headline in headlines:
        score = analyzer.polarity_scores(headline)
        scores.append(score['compound'])

    return round(sum(scores) / len(scores), 4)

if __name__ == "__main__":
    for ticker in TICKERS:
        score = get_sentiment_score(ticker)
        print(f"{ticker}: {score}")