from textblob import TextBlob
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# Example text
texts = [
    "I love this product! It's amazing.",
    "This service is terrible, I'm unhappy.",
    "It's okay, nothing special."
]

# Sentiment analysis
for t in texts:
    polarity = TextBlob(t).sentiment.polarity
    print(f"Text: {t} | Polarity: {polarity}")

# Generate a simple WordCloud
all_text = " ".join(texts)
wc = WordCloud(width=800, height=400, background_color='white').generate(all_text)

plt.figure(figsize=(10,5))
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')
plt.show()
