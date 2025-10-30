import pandas as pd
import re
import logging
from config import RAW_DATA_FILE, OUTPUT_PARQUET


def clean_text(text):
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#\w+", "", text)
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    return text.lower().strip()


def process_and_store():
    df = pd.read_json(RAW_DATA_FILE)
    df.drop_duplicates(subset=["content"], inplace=True)
    df["cleaned_content"] = df["content"].apply(clean_text)
    df.to_parquet(OUTPUT_PARQUET, index=False)
    logging.info(f"Cleaned and stored {len(df)} tweets.")
    return df
