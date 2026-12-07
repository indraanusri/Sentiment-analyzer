text = input("Enter a sentence: ")

good_words = ["happy", "good", "great", "love", "nice", "super"]
bad_words = ["sad", "bad", "angry", "hate", "worst"]

text = text.lower()

if any(word in text for word in good_words):
    print("Positive 😊")
elif any(word in text for word in bad_words):
    print("Negative 😔")
else:
    print("Neutral 🙂")
