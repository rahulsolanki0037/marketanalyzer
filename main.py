from src.scraper import collect_all_tweets
from src.processor import process_and_store
from src.analyzer import generate_signals
from src.visualizer import plot_signals


def main():
    print("Starting Real-Time Market Sentiment Analyzer...")
    collect_all_tweets()
    df = process_and_store()
    analyzed = generate_signals(df)
    plot_signals(analyzed)
    print("Analysis complete. Results saved to 'data/' folder.")


if __name__ == "__main__":
    main()