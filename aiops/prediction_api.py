
from fastapi import FastAPI, HTTPException
from pathlib import Path
import pandas as pd
import joblib

app = FastAPI(
    title="OpsPilot AI Prediction API",
    description="API for detecting unusual application traffic",
    version="1.0.0"
)

MODEL_FILE = "aiops/models/isolation_forest.pkl"
DATA_FILE = "aiops/data/clean_metrics.csv"


@app.get("/")
def home():
    return {
        "message": "Welcome to OpsPilot AI Prediction API"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/predict")
def predict():

    if not Path(MODEL_FILE).exists():
        raise HTTPException(
            status_code=500,
            detail="Trained model not found"
        )

    if not Path(DATA_FILE).exists():
        raise HTTPException(
            status_code=500,
            detail="Metrics dataset not found"
        )

    try:
        model = joblib.load(MODEL_FILE)
        df = pd.read_csv(DATA_FILE)

        X = df[["request_rate"]]
        predictions = model.predict(X)

        results = []

        for index, prediction in enumerate(predictions):
            results.append({
                "timestamp": str(df.iloc[index]["timestamp"]),
                "request_rate": float(df.iloc[index]["request_rate"]),
                "status": "Normal" if prediction == 1 else "Anomaly"
            })

        anomaly_count = sum(
            result["status"] == "Anomaly" for result in results
        )

        return {
            "total_observations": len(results),
            "normal_observations": len(results) - anomaly_count,
            "anomalies_detected": anomaly_count,
            "predictions": results
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
