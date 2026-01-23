"""
Task 3 – Data Visualization  Matplotlib Basics
Project: Book Reviews Analysis
Objective: Visualize average book ratings across different price ranges
using real cleaned data
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

# =============================
# 1. Load Cleaned Dataset
# =============================

df = pd.read_csv("data/eda-cleaned_books.csv")

print("Cleaned dataset loaded.")
print("Dataset shape:", df.shape)

# =============================
# 2. Create Price Ranges
# =============================
# Categorize prices into Low, Medium, High

df["Price_Range"] = pd.cut(
    df["price"],
    bins=[0, 10, 20, df["price"].max()],
    labels=["Low", "Medium", "High"]
)

print("Price ranges created.")

# =============================
# 3. Aggregate Average Ratings
# =============================
# Compute mean rating per price range

avg_rating_by_price = (
    df.groupby("Price_Range", observed=True)["rating"]
    .mean()
    .reset_index()
    .sort_values("rating", ascending=False)
)


print("Average ratings calculated by price range.")

# =============================
# 4. Create Charts Directory
# =============================

charts_dir = "charts"
os.makedirs(charts_dir, exist_ok=True)

print("Charts directory ready.")

# =============================
# 5. Initialize Figure and Axes
# =============================

fig, ax = plt.subplots(figsize=(8, 5))

# =============================
# 6. Create Bar Chart
# =============================

ax.bar(
    avg_rating_by_price["Price_Range"],
    avg_rating_by_price["rating"]
)

print("Bar chart created.")

# =============================
# 7. Annotate Bars
# =============================

for index, value in enumerate(avg_rating_by_price["rating"]):
    ax.text(index, value + 0.02, f"{value:.2f}", ha="center")

print("Bar values annotated.")

# =============================
# 8. Titles and Labels
# =============================

ax.set_title(
    "Books Priced Between X–Y Receive the Highest Average Ratings",
    fontsize=14
)

ax.set_xlabel("Price Range")
ax.set_ylabel("Average Rating")

# =============================
# 9. Remove Visual Clutter
# =============================

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

print("Visual clutter removed.")

# =============================
# 10. Save Chart
# =============================

chart_path = os.path.join(
    charts_dir,
    "avg_rating_by_price_range_real_data.png"
)

plt.tight_layout()
plt.savefig(chart_path, dpi=300)

print(f"Chart saved to: {chart_path}")

# =============================
# 11. Display Plot
# =============================

plt.show()
