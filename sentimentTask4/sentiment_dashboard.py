# --------------------------------
# Task 4 - Sentiment Analysis
# --------------------------------

# analysis/sentiment_dashboard.py

from collections import Counter
import matplotlib.pyplot as plt
import seaborn as sns
from sentimentTask4.sentiment_analysis import analysis_results
import os

# -------------------------
# Create charts folder
# -------------------------
charts_dir = "charts"
os.makedirs(charts_dir, exist_ok=True)

# -------------------------
# Prepare Data
# -------------------------
sentiment_counts = Counter([r['sentiment'] for r in analysis_results])

emotion_counts = Counter()
for r in analysis_results:
    emotion_counts.update(r['emotions'])

ratings = [r['rating'] for r in analysis_results]
sentiments = [r['sentiment'] for r in analysis_results]

# -------------------------
# Dashboard Figure
# -------------------------
sns.set(style="whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 1️⃣ Sentiment Distribution
sns.barplot(
    x=list(sentiment_counts.keys()),
    y=list(sentiment_counts.values()),
    hue=list(sentiment_counts.keys()),
    palette="coolwarm",
    legend=False, ax=axes[0, 0]
)
axes[0, 0].set_title('Sentiment Distribution')
axes[0, 0].set_ylabel('Number of Reviews')
axes[0, 0].set_xlabel('Sentiment')

# 2️⃣ Emotion Distribution
sns.barplot(
    x=list(emotion_counts.keys()),
    y=list(emotion_counts.values()),
    hue=list(emotion_counts.keys()),
    palette='Set2',
    legend=False,
    ax=axes[0, 1]
)

axes[0, 1].set_title('Emotion Distribution')
axes[0, 1].set_ylabel('Frequency')
axes[0, 1].set_xlabel('Emotion')

# 3️⃣ Ratings vs Sentiment
sns.boxplot(
    x=sentiments,
    y=ratings,
    hue=sentiments,
    palette='pastel',
    legend=False,
    ax=axes[1, 0]
)

axes[1, 0].set_title('Ratings by Sentiment')
axes[1, 0].set_xlabel('Sentiment')
axes[1, 0].set_ylabel('Ratings')

# 4️⃣ Sentiment Proportion Pie Chart
axes[1, 1].pie(
    sentiment_counts.values(),
    labels=sentiment_counts.keys(),
    autopct='%1.1f%%',
    colors=sns.color_palette('coolwarm', len(sentiment_counts)),
    startangle=140
)
axes[1, 1].set_title('Sentiment Proportions')

plt.tight_layout()
plt.savefig(os.path.join(charts_dir, "sentiment_dashboard.png"))  # Save entire dashboard
plt.show()

# -------------------------
# 5️⃣ Insights
# -------------------------
print("\n--- Insights ---")
most_common_sentiment = sentiment_counts.most_common(1)[0]
print(f"Most common sentiment: {most_common_sentiment[0]} ({most_common_sentiment[1]} reviews)")

most_common_emotion = emotion_counts.most_common(1)[0]
print(f"Most common emotion: {most_common_emotion[0]} ({most_common_emotion[1]} occurrences)")

positive_count = sentiment_counts.get('Positive', 0)
negative_count = sentiment_counts.get('Negative', 0)
neutral_count = sentiment_counts.get('Neutral', 0)
total_reviews = positive_count + negative_count + neutral_count

print(f"Positive reviews: {positive_count} ({positive_count/total_reviews*100:.1f}%)")
print(f"Negative reviews: {negative_count} ({negative_count/total_reviews*100:.1f}%)")
print(f"Neutral reviews: {neutral_count} ({neutral_count/total_reviews*100:.1f}%)")
