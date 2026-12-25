
import pandas as pd

INPUT_FILE = "aiops/data/prometheus_metrics.csv"
OUTPUT_FILE = "aiops/data/clean_metrics.csv"


def prepare_dataset():
    df = pd.read_csv(INPUT_FILE)

    df = df[df["path"] == "/health"].copy()

    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)

    df = df.sort_values("timestamp")

    df = df[["timestamp", "request_rate"]]

    df = df.dropna()

    df.to_csv(OUTPUT_FILE, index=False)

    print("Dataset prepared successfully!")
    print(df.describe())
    print("Total observations:", len(df))
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    prepare_dataset()
