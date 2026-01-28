# --------------------------------
# Task 4- Sentimental Analysis :
# --------------------------------

# NLP fundamentals and use cases
# Text preprocessing techniques
# Lexicon-based sentiment analysis (TextBlob, VADER)
# Emotion detection and classification
# run"python -m sentimentTask4.sentiment_analysis"

import pandas as pd
import os
import re
from collections import Counter
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.sentiment import SentimentIntensityAnalyzer
from nltk.tokenize import TreebankWordTokenizer
from data.amazon_reviews import amazon_reviews

# Download NLTK resources
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('vader_lexicon')

# Initialize tokenizer and sentiment analyzer
tokenizer = TreebankWordTokenizer()
sia = SentimentIntensityAnalyzer()

# -------------------------
# 1️⃣ Text Preprocessing
# -------------------------
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+|[^a-z\s]", "", text)

    # Use Treebank tokenizer instead of word_tokenize
    tokens = tokenizer.tokenize(text)

    stop_words = set(stopwords.words("english"))
    negations = {"not", "no", "never"}

    tokens = [word for word in tokens if word not in stop_words or word in negations]

    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(word, pos="v") for word in tokens]

    return tokens

# -------------------------
# 2️⃣ Sentiment Analysis
# -------------------------
def vader_sentiment(text):
    score = sia.polarity_scores(text)['compound']
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"

# -------------------------
# 3️⃣ Emotion Detection
# -------------------------
emotion_lexicon = {
    "love": "joy",
    "amazing": "joy",
    "happy": "joy",
    "hate": "anger",
    "terrible": "anger",
    "worst": "anger",
    "angry": "anger",
    "disappointed": "sadness",
    "late": "sadness",
    "fine": "neutral"
}

def detect_emotions(tokens):
    emotions = []
    for word in tokens:
        if word in emotion_lexicon:
            emotions.append(emotion_lexicon[word])
    return Counter(emotions)

# -------------------------
# 4️⃣ Run Analysis
# -------------------------
analysis_results = []

for review in amazon_reviews:
    tokens = preprocess_text(review["review_text"])
    sentiment = vader_sentiment(review["review_text"])
    emotions = detect_emotions(tokens)

    analysis_results.append({
        "review_id": review["review_id"],
        "rating": review["rating"],
        "sentiment": sentiment,
        "emotions": emotions
    })

# -------------------------
# 5️⃣ Print Results
# -------------------------
for r in analysis_results:
    print(r)

# -------------------------
# 6️⃣ Save results to CSV
# -------------------------
output_dir = "outputs"
os.makedirs(output_dir, exist_ok=True)

df = pd.DataFrame([
    {
        "review_id": r["review_id"],
        "rating": r["rating"],
        "sentiment": r["sentiment"],
        "emotions": ", ".join(r["emotions"].elements())
    }
    for r in analysis_results
])

csv_path = os.path.join(output_dir, "sentiment_analysis_results.csv")
df.to_csv(csv_path, index=False)

print(f"\n✅ CSV file successfully saved to: {csv_path}")
