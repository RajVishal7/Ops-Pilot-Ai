
import pandas as pd
import joblib
from pathlib import Path

# File paths
MODEL_FILE = "aiops/models/isolation_forest.pkl"
DATA_FILE = "aiops/data/clean_metrics.csv"


def predict_anomalies():

    # Check if the trained model exists
    if not Path(MODEL_FILE).exists():
        print("Model file not found. Please train the model first.")
        return

    # Check if the dataset exists
    if not Path(DATA_FILE).exists():
        print("Dataset not found. Please prepare the dataset first.")
        return

    # Load the trained ML model
    model = joblib.load(MODEL_FILE)

    # Load application metrics
    df = pd.read_csv(DATA_FILE)

    # Select request rate as the input feature
    X = df[["request_rate"]]

    # Predict normal traffic and anomalies
    predictions = model.predict(X)

    # Convert predictions into readable labels
    df["status"] = [
        "Normal" if prediction == 1 else "Anomaly"
        for prediction in predictions
    ]

    # Display prediction results
    print("\n========== OpsPilot AI Prediction Results ==========")
    print(df[["timestamp", "request_rate", "status"]])

    # Display prediction summary
    print("\n========== Prediction Summary ==========")
    print(df["status"].value_counts())

    print("\nPrediction completed successfully!")


if __name__ == "__main__":
    predict_anomalies()
