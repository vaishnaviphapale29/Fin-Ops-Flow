
from pathlib import Path

import pandas as pd
import numpy as np


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "outputs" / "integrated_usage_cost.csv"
OUTPUT_FILE = BASE_DIR / "data" / "raw" / "revenue_data.csv"


def load_usage_data():
    """Load integrated billing and usage data."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    df = pd.read_csv(INPUT_FILE)

    required_columns = ["Date", "Provider", "Account_ID", "DAU"]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    return df


def generate_revenue(df):
    """Generate simulated revenue for each account and date."""

    rng = np.random.default_rng(42)

    df = df.copy()

    # Simulated average revenue per active user
    revenue_per_user = rng.uniform(0.20, 0.80, size=len(df))

    df["Revenue_Per_User_USD"] = np.round(revenue_per_user, 4)

    df["Revenue_USD"] = np.round(
        df["DAU"] * df["Revenue_Per_User_USD"],
        2
    )

    return df


def save_revenue_data(df):
    """Save generated revenue dataset."""

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(OUTPUT_FILE, index=False)

    print(f"\nRevenue dataset saved: {OUTPUT_FILE}")
    print(f"Total records: {len(df)}")
    print(f"Total simulated revenue: ${df['Revenue_USD'].sum():,.2f}")


def main():
    print("Starting Revenue Data Generation...")

    df = load_usage_data()

    revenue_df = generate_revenue(df)

    save_revenue_data(revenue_df)

    print("\nRevenue data generation completed successfully!")


if __name__ == "__main__":
    main()
