
import os
from pathlib import Path

import pandas as pd
import requests


BASE_DIR = Path(__file__).resolve().parent.parent

ANOMALY_FILE = (
    BASE_DIR / "outputs" / "anomaly_detection_results.csv"
)


def load_anomaly_data():

    if not ANOMALY_FILE.exists():
        raise FileNotFoundError(
            f"Anomaly report not found: {ANOMALY_FILE}"
        )

    data = pd.read_csv(ANOMALY_FILE)

    if "Anomaly_Status" in data.columns:
        anomaly_column = "Anomaly_Status"
        anomalies = data[
            data[anomaly_column].astype(str).str.lower() == "anomaly"
        ]

    elif "Status" in data.columns:
        anomaly_column = "Status"
        anomalies = data[
            data[anomaly_column].astype(str).str.lower() == "anomaly"
        ]

    elif "Anomaly_Label" in data.columns:
        anomalies = data[data["Anomaly_Label"] == -1]

    elif "Anomaly" in data.columns:
        anomalies = data[
            data["Anomaly"].astype(str).str.lower() == "anomaly"
        ]

    else:
        raise ValueError(
            "Could not identify the anomaly status column. "
            f"Available columns: {list(data.columns)}"
        )

    return anomalies


def send_webhook_alerts():

    print("Starting Discord Webhook Alert System...")

    webhook_url = os.getenv("DISCORD_WEBHOOK_URL")

    if not webhook_url:
        print("ERROR: Discord Webhook URL is not configured.")
        return

    try:
        anomalies = load_anomaly_data()

        print("Detected anomalies:", len(anomalies))

        if anomalies.empty:
            print("No anomalies found. No alert required.")
            return

        messages = [
            "**FinOpsFlow - Cloud Cost Anomaly Alert**",
            f"**Total Anomalies Detected:** {len(anomalies)}",
            ""
        ]

        for _, row in anomalies.iterrows():

            messages.append(
                f"**Provider:** {row['Provider']}\n"
                f"**Account:** {row['Account_ID']}\n"
                f"**Date:** {row['Date']}\n"
                f"**Cloud Cost:** ${row['Total_Cost_USD']:,.2f}\n"
                f"**Anomaly Score:** {row['Anomaly_Score']:.6f}\n"
                "---"
            )

        # Discord messages have a 2000-character content limit.
        # Send records in separate messages if required.
        chunks = []
        current_message = ""

        for section in messages:
            if len(current_message) + len(section) + 1 > 1900:
                chunks.append(current_message)
                current_message = section
            else:
                current_message += "\n" + section

        if current_message:
            chunks.append(current_message)

        for message in chunks:

            response = requests.post(
                webhook_url,
                json={"content": message},
                timeout=15
            )

            response.raise_for_status()

        print("SUCCESS: Discord alerts sent successfully!")
        print("Total alert records:", len(anomalies))

    except (FileNotFoundError, ValueError, KeyError) as error:
        print("Data error:", error)

    except requests.exceptions.RequestException as error:
        print("Webhook error:", error)


if __name__ == "__main__":
    send_webhook_alerts()
