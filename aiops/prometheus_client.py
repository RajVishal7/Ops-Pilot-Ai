
import requests
import pandas as pd
from datetime import datetime, timezone
from pathlib import Path

PROMETHEUS_URL = "http://localhost:9090"

DATA_FILE = Path("aiops/data/prometheus_metrics.csv")


def get_prometheus_metrics(query):
    url = f"{PROMETHEUS_URL}/api/v1/query"

    response = requests.get(
        url,
        params={"query": query},
        timeout=10
    )

    response.raise_for_status()
    result = response.json()

    if result["status"] != "success":
        raise RuntimeError("Prometheus query failed")

    return result["data"]["result"]


def save_metrics_to_csv(metrics):
    rows = []

    for metric in metrics:
        labels = metric["metric"]

        rows.append({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "metric_name": "http_request_rate",
            "path": labels.get("path"),
            "request_rate": float(metric["value"][1])
        })

    if not rows:
        print("No metrics received from Prometheus.")
        return

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    df = pd.DataFrame(rows)

    df.to_csv(
        DATA_FILE,
        mode="a",
        header=not DATA_FILE.exists(),
        index=False
    )

    print(f"Saved {len(df)} metric records to {DATA_FILE}")


if __name__ == "__main__":
    query = 'sum by (path) (rate(opspilot_http_requests_total[1m]))'

    metrics = get_prometheus_metrics(query)

    save_metrics_to_csv(metrics)
