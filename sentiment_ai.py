import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

nltk.download('vader_lexicon')

def sentiment_from_news(news_list):
    sia = SentimentIntensityAnalyzer()
    scores = [sia.polarity_scores(n)['compound'] for n in news_list]
    return sum(scores) / len(scores)
