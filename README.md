# Book Review Data Analysis Project

This project analyzes book data scraped from an online bookstore to uncover insights about pricing, ratings, and patterns in reader satisfaction. The project follows a structured data analysis workflow from web scraping to exploratory data analysis and visualization.


## Project Tasks

### Task 1: Web Scraping
- Scraped book data including title, price, rating, and availability
- Saved raw data into CSV format
- Performed initial inspection and preprocessing

### Task 2: Exploratory Data Analysis (EDA)
- Cleaned and prepared scraped data
- Converted prices and ratings into numeric formats
- Performed statistical analysis (mean, median, mode, distributions)
- Analyzed trends, patterns, and anomalies
- Identified value-for-money and overpriced books
- Documented findings in a detailed EDA report

## Key Insights (EDA)

- Book prices are not strongly correlated with ratings
- Highly rated books tend to be more affordable
- Several expensive books received low ratings
- The dataset is balanced and suitable for further analysis

## Tools & Technologies

- Python
- Pandas
- NumPy
- BeautifulSoup
- Matplotlib / Seaborn (Task 3)
- Git & GitHub

### Task 3: Data Visualization 
- Visualize price and rating distributions
- Explore relationships between variables
- Highlight anomalies using charts

# Book Reviews Dashboard Summary

## Objective
Analyze the relationship between book prices and customer ratings.

## Key Insights

### 1. Rating Distribution
Most book ratings fall between 3 and 5, indicating generally positive reviews across the dataset.

### 2. Ratings by Price Range
Books in the medium price range tend to have higher and more consistent ratings compared to low and high-priced books.

### 3. Average Rating by Price
The bar chart shows that medium-priced books achieve the highest average rating, suggesting optimal perceived value.

### 4. Price vs Rating Relationship
The scatter plot reveals no strong linear relationship between price and rating, indicating that higher price does not guarantee better reviews.

## Conclusion
Book quality, rather than price alone, appears to be the primary driver of customer satisfaction.


### Task 4: Sentiment Analysis (Planned)
- Apply sentiment analysis to book reviews
- Compare sentiment scores with numeric ratings


## Data Visualization & Insights

### Rating Distribution
Most books in the dataset receive ratings between 3 and 5, with a strong concentration around rating 4, indicating generally positive reader sentiment.

### Ratings Across Price Ranges
Medium-priced books tend to receive higher and more consistent ratings compared to lower- and higher-priced alternatives, suggesting perceived value plays a role in user satisfaction.

### Price vs Rating Relationship
There is no strong correlation between book price and rating, indicating that higher-priced books do not necessarily deliver better user experiences.

## 📊 Data Visualization (Task 3)

This project includes a complete visualization pipeline using Matplotlib and Seaborn.

### Visualizations
- Rating distribution histogram
- Ratings across price ranges (boxplot)
- Average rating by price range (bar chart)
- Price vs rating relationship (scatter plot)

### Key Insight
Medium-priced books consistently receive higher average ratings, suggesting that readers perceive the best value within this range.

All charts are generated programmatically and saved to the `charts/` directory.

Amazon Reviews Sentiment & Emotion Analysis

- Lexicon-based sentiment analysis using VADER
- Emotion detection using NRC-style lexicon
- Applied to Amazon product reviews
- Visualized sentiment trends and emotion patterns

# 📚 Amazon Book Review Sentiment Analysis

## 📌 Project Overview
This project analyzes Amazon book reviews using **Natural Language Processing (NLP)** techniques to:
- Classify reviews as **Positive, Negative, or Neutral**
- Detect **emotions** (joy, anger, sadness, neutral)
- Visualize sentiment trends and patterns
- Generate insights useful for **product improvement and marketing**

This project was built as part of a **Data Analysis Internship – Task 4: Sentiment Analysis**.

---

## 🧠 Techniques Used
- Text preprocessing (cleaning, tokenization, lemmatization)
- Lexicon-based sentiment analysis (**VADER**)
- Emotion detection using custom emotion lexicons
- Data visualization with **Seaborn & Matplotlib**

---

## 🗂️ Project Structure

Book Review Project/
├── analysis/
│ ├── analysis-eda.py
│ ├── analysis-edadataclean.py
│ └── analysis-edastatistical.py
│ ├── analysis.py
│ ├── edadatastructure.py
│ └── edatrendpattern.py
├── charts/
│ ├─ sentiment_dashboard.png
│ ├── 
│ └── 
│
├── data/
│ └── amazon_reviews.py
│
├── scraper/
│ ├── books_scraper.py
│ 
│ 
├── sentiment/
│ ├── sentiment_analysis.py
│ ├── sentiment_visualization.py
│ └── sentiment_dashboard.py
├── visualization/
│ 
│ ├── matpriceratingplot.py
│ └── seavis.py
│
├── outputs/
│ └── sentiment_analysis_results.csv
│
├── requirements.txt
└── README.md
