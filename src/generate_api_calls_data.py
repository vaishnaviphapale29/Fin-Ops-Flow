
from pathlib import Path
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent

DAU_FILE = BASE_DIR / "data" / "raw" / "dau_data.csv"
OUTPUT_FILE = BASE_DIR / "data" / "raw" / "api_calls_data.csv"

rng = np.random.default_rng(100)


def load_dau_data():
    if not DAU_FILE.exists():
        raise FileNotFoundError("DAU dataset not found. Generate DAU data first.")

    return pd.read_csv(DAU_FILE)


def generate_api_calls(dau_data):
    dau_data["Date"] = pd.to_datetime(dau_data["Date"])

    # Generate average API requests per active user
    api_calls_per_user = rng.integers(
        20, 101, size=len(dau_data)
    )

    dau_data["API_Calls"] = (
        dau_data["DAU"] * api_calls_per_user
    )

    api_data = dau_data[
        ["Date", "Account_ID", "API_Calls"]
    ].copy()

    return api_data


def main():
    try:
        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

        dau_data = load_dau_data()
        api_data = generate_api_calls(dau_data)

        api_data.to_csv(OUTPUT_FILE, index=False)

        print("API Calls dataset generated successfully!")
        print(f"Total records: {len(api_data)}")
        print(f"Total API Calls: {api_data['API_Calls'].sum():,}")
        print(f"Output: {OUTPUT_FILE}")

        print("\nAPI Calls Dataset Preview:")
        print(api_data.head())

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
