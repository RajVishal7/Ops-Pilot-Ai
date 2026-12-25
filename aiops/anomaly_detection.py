cat > aiops/train.py <<'PY'
import pandas as pd
from sklearn.ensemble import IsolationForest

INPUT_FILE = "aiops/data/clean_metrics.csv"


def detect_anomalies():
    # Load the cleaned dataset
    df = pd.read_csv(INPUT_FILE)

    # Select request_rate as the ML feature
    X = df[["request_rate"]]

    # Create the Isolation Forest model
    model = IsolationForest(
        contamination=0.10,
        random_state=42
    )

    # Train the model and predict anomalies
    df["anomaly"] = model.fit_predict(X)

    # Convert predictions into readable labels
    df["status"] = df["anomaly"].map({
        1: "Normal",
        -1: "Anomaly"
    })

    # Display the results
    print("\nAnomaly Detection Results:")
    print(df[["timestamp", "request_rate", "status"]])

    print("\nSummary:")
    print(df["status"].value_counts())

    return df


if __name__ == "__main__":
    detect_anomalies()

