
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
import joblib


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "outputs" / "integrated_usage_cost.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
VISUAL_DIR = OUTPUT_DIR / "visualizations"

OUTPUT_DIR.mkdir(exist_ok=True)
VISUAL_DIR.mkdir(parents=True, exist_ok=True)


# Features used for anomaly detection
FEATURES = [
    "Total_Cost_USD",
    "DAU",
    "API_Calls",
    "Cost_Per_User_USD",
    "Cost_Per_API_Call_USD"
]


def load_data():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    data = pd.read_csv(INPUT_FILE)

    required_columns = [
        "Date", "Provider", "Account_ID"
    ] + FEATURES

    missing = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    data["Date"] = pd.to_datetime(data["Date"])

    for column in FEATURES:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    data[FEATURES] = data[FEATURES].replace(
        [float("inf"), float("-inf")], pd.NA
    )

    data = data.dropna(subset=FEATURES).copy()

    if len(data) < 10:
        raise ValueError("Not enough valid records for anomaly detection.")

    return data


def detect_anomalies(data):
    model = IsolationForest(
        n_estimators=200,
        contamination=0.05,
        random_state=42
    )

    predictions = model.fit_predict(data[FEATURES])

    data["Anomaly_Status"] = [
        "Anomaly" if value == -1 else "Normal"
        for value in predictions
    ]

    data["Anomaly_Score"] = model.decision_function(
        data[FEATURES]
    )

    model_path = OUTPUT_DIR / "isolation_forest_model.pkl"
    joblib.dump(model, model_path)

    return data


def save_reports(data):
    result_path = OUTPUT_DIR / "anomaly_detection_results.csv"
    summary_path = OUTPUT_DIR / "anomaly_summary.csv"

    data.to_csv(result_path, index=False)

    total_records = len(data)
    anomaly_count = (data["Anomaly_Status"] == "Anomaly").sum()
    normal_count = total_records - anomaly_count

    summary = pd.DataFrame([{
        "Total_Records": total_records,
        "Normal_Records": normal_count,
        "Anomaly_Records": anomaly_count,
        "Anomaly_Percentage": round(
            anomaly_count / total_records * 100, 2
        )
    }])

    summary.to_csv(summary_path, index=False)

    print("\nANOMALY DETECTION SUMMARY")
    print(summary.to_string(index=False))

    print("\nAnomaly Records:")
    print(
        data[data["Anomaly_Status"] == "Anomaly"][
            ["Date", "Provider", "Account_ID",
             "Total_Cost_USD", "Anomaly_Score"]
        ].to_string(index=False)
    )

    print(f"\nResults saved: {result_path}")
    print(f"Summary saved: {summary_path}")


def create_visualization(data):
    normal = data[data["Anomaly_Status"] == "Normal"]
    anomalies = data[data["Anomaly_Status"] == "Anomaly"]

    plt.figure(figsize=(11, 6))

    plt.scatter(
        normal["Total_Cost_USD"],
        normal["Cost_Per_User_USD"],
        label="Normal",
        alpha=0.7
    )

    plt.scatter(
        anomalies["Total_Cost_USD"],
        anomalies["Cost_Per_User_USD"],
        label="Anomaly",
        marker="x",
        s=100
    )

    plt.title("Cloud Cost Anomaly Detection")
    plt.xlabel("Total Cloud Cost (USD)")
    plt.ylabel("Cost Per User (USD)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    chart_path = VISUAL_DIR / "cloud_cost_anomalies.png"
    plt.savefig(chart_path, dpi=300)
    plt.show()
    plt.close()

    print(f"Visualization saved: {chart_path}")


def main():
    print("Starting Isolation Forest Anomaly Detection...")

    data = load_data()
    print(f"Loaded records: {len(data)}")

    results = detect_anomalies(data)

    save_reports(results)
    create_visualization(results)

    print("\nAnomaly detection completed successfully!")


if __name__ == "__main__":
    main()
