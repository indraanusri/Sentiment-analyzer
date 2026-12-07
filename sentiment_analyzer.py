# Sentiment Analyzer
# Project by: indraanusri

from textblob import TextBlob

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"

while True:
    review = input("Enter your review: ")
    if review.lower() == "exit":
        break
    print("Result:", analyze_sentiment(review))
