
import pandas as pd
import mlflow
import mlflow.sklearn
import joblib

from pathlib import Path
from sklearn.ensemble import IsolationForest

# File paths
DATA_FILE = "aiops/data/clean_metrics.csv"
MODEL_FILE = "aiops/models/isolation_forest.pkl"


def train_model():

    # Check whether the dataset exists
    if not Path(DATA_FILE).exists():
        print("Dataset not found. Please prepare the dataset first.")
        return

    # Load the cleaned dataset
    df = pd.read_csv(DATA_FILE)
    X = df[["request_rate"]]

    # Create MLflow experiment
    mlflow.set_experiment("OpsPilot-AI-Anomaly-Detection")

    with mlflow.start_run():

        contamination = 0.1
        random_state = 42

        # Create Isolation Forest model
        model = IsolationForest(
            contamination=contamination,
            random_state=random_state
        )

        # Train the model
        model.fit(X)

        # Save model locally for prediction.py
        Path("aiops/models").mkdir(parents=True, exist_ok=True)
        joblib.dump(model, MODEL_FILE)

        print("Model saved successfully:", MODEL_FILE)

        # Predict training dataset
        predictions = model.predict(X)

        anomaly_count = int((predictions == -1).sum())
        normal_count = int((predictions == 1).sum())

        # Track parameters in MLflow
        mlflow.log_param("algorithm", "IsolationForest")
        mlflow.log_param("contamination", contamination)
        mlflow.log_param("random_state", random_state)

        # Track metrics in MLflow
        mlflow.log_metric("normal_observations", normal_count)
        mlflow.log_metric("anomalies_detected", anomaly_count)
        mlflow.log_metric("total_observations", len(X))

        # Save model artifact in MLflow
        mlflow.sklearn.log_model(
            model,
            name="anomaly_detection_model",
            skops_trusted_types=["sklearn.tree._tree.Tree"]
        )

        print("\nMLflow training completed!")
        print("Total observations:", len(X))
        print("Normal observations:", normal_count)
        print("Anomalies detected:", anomaly_count)
        print("MLflow run ID:", mlflow.active_run().info.run_id)


if __name__ == "__main__":
    train_model()
