import matplotlib.pyplot as plt


def plot_signals(df):
    sampled = df.sample(n=min(300, len(df)), random_state=42)
    plt.figure(figsize=(10, 5))
    plt.scatter(range(len(sampled)), sampled["composite_signal"], alpha=0.5)
    plt.title("Composite Trading Signals")
    plt.xlabel("Tweet Sample")
    plt.ylabel("Signal Strength")
    plt.tight_layout()
    plt.savefig("data/signal_plot.png")
