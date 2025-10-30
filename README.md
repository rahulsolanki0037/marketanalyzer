# Real-Time Market Sentiment Analyzer

A production-style Python project for real-time collection, cleaning, and sentiment analysis of Indian stock market discussions on Twitter/X.

---

## 🚀 Features

- Scrapes tweets for hashtags like **#nifty50**, **#sensex**, **#banknifty**, etc.
- Cleans and normalizes text data.
- Stores processed data in Parquet format.
- Generates quantitative **trading sentiment signals** using TF-IDF + PCA.
- Visualizes results efficiently using sampled plotting.

---

## ⚙️ Setup Instructions

```bash
git clone https://github.com/<your-username>/market_sentiment_analyzer.git
cd market_sentiment_analyzer
pip install -r requirements.txt
python main.py
```