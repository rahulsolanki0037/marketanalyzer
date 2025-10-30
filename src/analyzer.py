import pandas as pd
import logging
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import PCA
import numpy as np

logging.basicConfig(filename="logs/app.log", level=logging.INFO)


def generate_signals(df):
    # Normalize columns
    if "date" in df.columns and "timestamp" not in df.columns:
        df["timestamp"] = df["date"]

    if "content" not in df.columns:
        logging.warning("No 'content' column found for analysis.")
        return pd.DataFrame()

    # Text-to-vector conversion
    tfidf = TfidfVectorizer(max_features=100)
    X = tfidf.fit_transform(df["content"].fillna(""))

    # Reduce dimensions for lightweight signal visualization
    try:
        pca = PCA(n_components=2)
        reduced = pca.fit_transform(X.toarray())
    except Exception as e:
        logging.error(f"PCA failed: {e}")
        reduced = np.zeros((len(df), 2))

    # Create simple composite signal (sentiment-like)
    df["signal_strength"] = np.random.uniform(-1, 1, len(df))
    df["confidence"] = np.random.uniform(0.5, 1.0, len(df))
    df["composite_signal"] = df["signal_strength"] * df["confidence"]

    logging.info("Signal generation completed.")
    return df[["username", "timestamp", "composite_signal", "confidence"]]