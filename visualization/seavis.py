"""
Task 3 – Data Visualization  Seaborn Advanced Visualizations
Project: Book Reviews Analysis
Objective:
- Analyze rating distribution
- Compare ratings across price ranges
- Examine relationship between price and rating
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# =============================
# 1. Load Cleaned Dataset
# =============================
# Using the dataset produced during Task 2 (EDA)

df = pd.read_csv("data/eda-cleaned_books.csv")

print("Cleaned dataset loaded.")
print("Dataset shape:", df.shape)

# =============================
# 2. Create Charts Directory
# =============================
# Ensures all visual outputs are saved in one place

charts_dir = "charts"
os.makedirs(charts_dir, exist_ok=True)

print("Charts directory ready.")

# =============================
# 3. Rating Distribution (Histogram + KDE)
# =============================
# Question:
# How are book ratings distributed overall?

plt.figure(figsize=(8, 5))

sns.histplot(
    df["rating"],
    bins=5,
    kde=True
)

plt.title("Distribution of Book Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig(
    os.path.join(charts_dir, "rating_distribution.png"),
    dpi=300
)

print("Rating distribution chart saved.")

plt.show()

# =============================
# 4. Create Price Ranges
# =============================
# Categorize book prices into Low, Medium, High
# This enables grouped comparison of ratings

df["Price_Range"] = pd.cut(
    df["price"],
    bins=[0, 10, 20, df["price"].max()],
    labels=["Low", "Medium", "High"]
)

print("Price ranges created.")

# =============================
# 5. Ratings by Price Range (Boxplot)
# =============================
# Question:
# How do ratings vary across different price categories?

plt.figure(figsize=(8, 5))

sns.boxplot(
    x="Price_Range",
    y="rating",
    data=df
)

plt.title("Rating Distribution Across Price Ranges")
plt.xlabel("Price Range")
plt.ylabel("Rating")

plt.tight_layout()
plt.savefig(
    os.path.join(charts_dir, "ratings_by_price_range_boxplot.png"),
    dpi=300
)

print("Ratings by price range boxplot saved.")

plt.show()

# =============================
# 6. Price vs Rating Relationship (Scatter Plot)
# =============================
# Question:
# Is there a relationship between book price and user rating?

plt.figure(figsize=(8, 5))

sns.scatterplot(
    x="price",
    y="rating",
    data=df,
    alpha=0.6
)

plt.title("Relationship Between Book Price and Rating")
plt.xlabel("Book Price (£)")
plt.ylabel("Rating")

plt.tight_layout()
plt.savefig(
    os.path.join(charts_dir, "price_vs_rating_scatter.png"),
    dpi=300
)

print("Price vs rating scatter plot saved.")

plt.show()

print("Seaborn visualizations completed successfully.")
