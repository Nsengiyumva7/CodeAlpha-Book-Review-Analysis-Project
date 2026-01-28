# --------------------------------
# Task 4 - Sentiment Analysis
# --------------------------------

# sentiment_visualization.py

from collections import Counter
import matplotlib.pyplot as plt
import seaborn as sns
from sentimentTask4.sentiment_analysis import analysis_results
import os

# -------------------------
# Create charts folder if it doesn't exist
# -------------------------
charts_dir = "charts"
os.makedirs(charts_dir, exist_ok=True)

# -------------------------
# 1️⃣ Prepare data for visualization
# -------------------------
# Sentiment counts
sentiment_counts = Counter([r['sentiment'] for r in analysis_results])

# Emotion counts
emotion_counts = Counter()
for r in analysis_results:
    emotion_counts.update(r['emotions'])

# Ratings and sentiments
ratings = [r['rating'] for r in analysis_results]
sentiments = [r['sentiment'] for r in analysis_results]

# -------------------------
# 2️⃣ Plot Sentiment Distribution
# -------------------------
plt.figure(figsize=(6, 4))
sns.barplot(x=list(sentiment_counts.keys()), y=list(sentiment_counts.values()), palette='coolwarm')
plt.title('Sentiment Distribution of Amazon Reviews')
plt.ylabel('Number of Reviews')
plt.xlabel('Sentiment')
plt.tight_layout()
plt.savefig(os.path.join(charts_dir, "sentiment_distribution.png"))  # Save in charts folder
plt.show()

# -------------------------
# 3️⃣ Plot Emotion Distribution
# -------------------------
plt.figure(figsize=(8, 4))
sns.barplot(x=list(emotion_counts.keys()), y=list(emotion_counts.values()), palette='Set2')
plt.title('Emotion Distribution in Amazon Reviews')
plt.ylabel('Frequency')
plt.xlabel('Emotions')
plt.tight_layout()
plt.savefig(os.path.join(charts_dir, "emotion_distribution.png"))  # Save in charts folder
plt.show()

# -------------------------
# 4️⃣ Plot Rating Distribution by Sentiment
# -------------------------
plt.figure(figsize=(6, 4))
sns.boxplot(x=sentiments, y=ratings, palette='pastel')
plt.title('Rating Distribution by Sentiment')
plt.ylabel('Ratings')
plt.xlabel('Sentiment')
plt.tight_layout()
plt.savefig(os.path.join(charts_dir, "ratings_by_sentiment.png"))  # Save in charts folder
plt.show()

# -------------------------
# 5️⃣ Insights
# -------------------------
print("\n--- Insights ---")

# Most common sentiment
most_common_sentiment = sentiment_counts.most_common(1)[0]
print(f"Most common sentiment: {most_common_sentiment[0]} ({most_common_sentiment[1]} reviews)")

# Most frequent emotion
most_common_emotion = emotion_counts.most_common(1)[0]
print(f"Most common emotion: {most_common_emotion[0]} ({most_common_emotion[1]} occurrences)")

# Positive vs Negative ratio
positive_count = sentiment_counts.get('Positive', 0)
negative_count = sentiment_counts.get('Negative', 0)
neutral_count = sentiment_counts.get('Neutral', 0)
total_reviews = positive_count + negative_count + neutral_count

print(f"Positive reviews: {positive_count} ({positive_count/total_reviews*100:.1f}%)")
print(f"Negative reviews: {negative_count} ({negative_count/total_reviews*100:.1f}%)")
print(f"Neutral reviews: {neutral_count} ({neutral_count/total_reviews*100:.1f}%)")
