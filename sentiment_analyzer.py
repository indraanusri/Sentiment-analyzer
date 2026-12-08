# Install dependency with: pip install textblob

from textblob import TextBlob

def analyze_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0:
        result = "Positive"
    elif polarity < 0:
        result = "Negative"
    else:
        result = "Neutral"
    return polarity, result

print("SENTIMENT ANALYZER")
print("------------------")
review = input("Enter a sentence or movie review: ")
score, result = analyze_sentiment(review)
print("\nSentiment Score:", round(score, 3))
print("Result:", result)
