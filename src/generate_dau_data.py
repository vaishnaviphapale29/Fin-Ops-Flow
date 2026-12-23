
from pathlib import Path
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent

AWS_FILE = BASE_DIR / "data" / "processed" / "Cleaned_aws_billing.csv"
AZURE_FILE = BASE_DIR / "data" / "processed" / "Cleaned_azure_billing.csv"

OUTPUT_DIR = BASE_DIR / "data" / "raw"
OUTPUT_FILE = OUTPUT_DIR / "dau_data.csv"

rng = np.random.default_rng(42)


def load_billing_data():
    aws = pd.read_csv(AWS_FILE)
    azure = pd.read_csv(AZURE_FILE)

    billing = pd.concat([aws, azure], ignore_index=True)

    billing["Date"] = pd.to_datetime(billing["Date"]).dt.normalize()

    return billing


def generate_dau_data(billing):
    dates = sorted(billing["Date"].dropna().unique())
    accounts = sorted(billing["Account_ID"].dropna().unique())

    records = []

    for date in dates:
        for account in accounts:
            dau = int(rng.integers(500, 5001))

            records.append({
                "Date": date,
                "Account_ID": account,
                "DAU": dau
            })

    return pd.DataFrame(records)


def main():
    try:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        billing = load_billing_data()
        dau_data = generate_dau_data(billing)

        dau_data.to_csv(OUTPUT_FILE, index=False)

        print("DAU dataset generated successfully!")
        print(f"Total records: {len(dau_data)}")
        print(f"Unique accounts: {dau_data['Account_ID'].nunique()}")
        print(f"Date range: {dau_data['Date'].min()} to {dau_data['Date'].max()}")
        print(f"Output: {OUTPUT_FILE}")

        print("\nDAU Dataset Preview:")
        print(dau_data.head())

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
