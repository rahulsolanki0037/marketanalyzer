import os
import json
import logging
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

try:
    import snscrape.modules.twitter as sntwitter
except ImportError:
    sntwitter = None

from config import HASHTAGS, TWEET_LIMIT, RAW_DATA_FILE

os.makedirs("logs", exist_ok=True)
os.makedirs("data", exist_ok=True)

logging.basicConfig(filename="logs/app.log", level=logging.INFO)


def scrape_tweets_for_hashtag(tag):
    tweets = []
    if sntwitter is None:
        logging.warning("snscrape not installed, using dummy data")
        now = datetime.utcnow().isoformat()
        return [
            {"id": 1, "content": f"Dummy tweet for {tag}",
                "username": "test_user", "timestamp": now},
            {"id": 2, "content": f"Market looks bullish for {tag}",
                "username": "investor123", "timestamp": now},
        ]

    try:
        for i, tweet in enumerate(sntwitter.TwitterSearchScraper(f'{tag} lang:en since:2025-10-25').get_items()):
            if i >= TWEET_LIMIT:
                break
            tweets.append({
                "id": tweet.id,
                "timestamp": str(tweet.date),
                "content": tweet.content,
                "username": tweet.user.username
            })
        logging.info(f"Collected {len(tweets)} tweets for {tag}")
    except Exception as e:
        logging.error(f"Failed to fetch tweets for {tag}: {e}")
        now = datetime.utcnow().isoformat()
        tweets = [
            {"id": 1, "content": f"Sample fallback tweet for {tag}",
                "username": "backup_user", "timestamp": now}
        ]

    return tweets


def collect_all_tweets():
    all_tweets = []
    with ThreadPoolExecutor() as executor:
        results = list(executor.map(scrape_tweets_for_hashtag, HASHTAGS))
    for r in results:
        all_tweets.extend(r)

    with open(RAW_DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(all_tweets, f, indent=4)
    logging.info(f"Saved {len(all_tweets)} total tweets to {RAW_DATA_FILE}")
    print(f"Collected and saved {len(all_tweets)} tweets.")