# 🎬 TMDB Movie Data Analysis

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A comprehensive data analysis project on **9,826 movies** from TMDB (The Movie Database), covering data cleaning, exploratory data analysis (EDA), visualization, feature engineering, machine learning modeling, and an interactive Streamlit dashboard.

---

## 📊 Dataset

The dataset contains metadata for **9,826 movies** across **43 languages** and **19 genres**, spanning from **1902 to 2024**.

| Column | Description |
|--------|-------------|
| `Release_Date` | Movie release date |
| `Title` | Movie title |
| `Overview` | Plot summary |
| `Popularity` | TMDB popularity score |
| `Vote_Count` | Number of votes |
| `Vote_Average` | Average rating (1–10) |
| `Original_Language` | Original language code (e.g., en, ja, fr) |
| `Genre` | Comma-separated genres (e.g., "Action, Adventure, Sci-Fi") |
| `Poster_Url` | TMDB poster image URL |

---

## 📁 Repository Structure

```
Netflix-Data/
├── mymoviedb.csv                          # Original raw dataset
├── mymoviedb_cleaned.csv                  # Cleaned & processed dataset
│
├── Netflix_Movie_Analysis.ipynb           # Full analysis notebook (5 modules)
├── Netflix_Movie_Analysis_Report.ipynb    # Professional analysis report
├── Netflix_Movie_Analysis_Report.pdf      # Exported PDF report
│
├── dashboard.py                           # Interactive Streamlit dashboard
├── dashboard_data.pkl                     # Cached metrics for dashboard
│
├── charts/                                # 8 high-resolution charts
│   ├── 01_language_distribution.png
│   ├── 02_yearly_trend.png
│   ├── 03_top_languages.png
│   ├── 04_genre_distribution.png
│   ├── 05_rating_analysis.png
│   ├── 06_correlation_heatmap.png
│   ├── 07_rating_trend.png
│   └── 08_genre_era_heatmap.png
│
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites

```bash
pip install pandas numpy matplotlib seaborn scikit-learn scipy jupyter streamlit plotly nbformat
```

### 1. Run the Full Analysis Notebook

```bash
jupyter notebook Netflix_Movie_Analysis.ipynb
```

Executes all 5 modules:
- **Data Cleaning & Preprocessing** — missing values, type conversion, date parsing, genre encoding
- **Exploratory Data Analysis (EDA)** — language distribution, yearly trends, genre popularity, rating analysis
- **Visualization** — 8 publication-quality charts
- **Feature Engineering** — multi-label encoding, TF-IDF, temporal features
- **Modeling & Evaluation** — rating prediction, popularity prediction, content-based recommendation system

### 2. View the Analysis Report

```bash
jupyter notebook Netflix_Movie_Analysis_Report.ipynb
```

A professional 8-chapter report with embedded charts covering business background, data cleaning methodology, core findings, modeling results, and 12 actionable business recommendations.

### 3. Launch the Interactive Dashboard

```bash
streamlit run dashboard.py
```

Then open **http://localhost:8501** in your browser.

The dashboard features:
- **3 tabs**: Overview | Genre Analysis | Data Explorer
- **5 real-time filters**: Year Range | Genre | Language | Rating Range | Season
- **4 KPI metric cards** with live filtering
- **Interactive Plotly charts** with hover tooltips
- **CSV export** for filtered data

---

## 🔑 Key Findings

| Insight | Detail |
|---------|--------|
| **Language Distribution** | English dominates at **77%**; Japanese ranks 2nd (6.6%), highlighting anime's global influence |
| **Content Growth** | Exponential growth since the 1990s; peaked in **2021** |
| **Top Genres** | **Drama** (most films), **Comedy**, **Thriller**; **Documentary** and **War** scored highest ratings |
| **Rating Profile** | Near-normal distribution; mean **6.6**, median **6.7** |
| **Rating Trend** | Slight decline in average ratings over decades (shifting standards) |
| **Best Model** | Random Forest achieved the best R² for both rating and popularity prediction |

---

## 🛠️ Tech Stack

| Category | Tools |
|----------|-------|
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Matplotlib, Seaborn, Plotly |
| **Machine Learning** | Scikit-learn (Random Forest, Gradient Boosting, Ridge, Linear Regression) |
| **NLP** | TF-IDF Vectorizer, TruncatedSVD |
| **Recommendation** | Cosine Similarity, Content-Based Filtering |
| **Dashboard** | Streamlit |
| **Notebook** | Jupyter, nbformat, nbconvert |

---

## 📈 Charts Gallery

| # | Chart | Description |
|---|-------|-------------|
| 1 | Language Distribution | Pie chart + English vs Non-English bar chart |
| 2 | Yearly Trend | Annual movie count with 3-year moving average |
| 3 | Top Languages | Top 20 languages/regions by movie count |
| 4 | Genre Distribution | Genre counts + Rating vs Popularity bubble chart |
| 5 | Rating Analysis | Histogram + category pie + era boxplots + vote scatter |
| 6 | Correlation Heatmap | Numeric feature correlations |
| 7 | Rating Trend | Dual-axis annual rating & popularity trends (1950–2024) |
| 8 | Genre × Era Heatmap | Average rating by genre across decades |

---

## 📝 License

This project is for educational and research purposes. The dataset is sourced from TMDB/Kaggle.

---

*Built with ❤️ using Python, Jupyter, and Streamlit.*
