
from pathlib import Path

import pandas as pd


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

REVENUE_FILE = BASE_DIR / "data" / "raw" / "revenue_data.csv"
COST_FILE = BASE_DIR / "outputs" / "integrated_usage_cost.csv"

OUTPUT_FILE = BASE_DIR / "outputs" / "account_profitability.csv"


def load_data():
    """Load revenue and cloud cost datasets."""

    if not REVENUE_FILE.exists():
        raise FileNotFoundError(f"Revenue file not found: {REVENUE_FILE}")

    if not COST_FILE.exists():
        raise FileNotFoundError(f"Cost file not found: {COST_FILE}")

    revenue = pd.read_csv(REVENUE_FILE)
    cost = pd.read_csv(COST_FILE)

    return revenue, cost



def calculate_profitability(revenue, cost):
    """Merge revenue and cost and calculate profitability."""

    keys = ["Date", "Provider", "Account_ID"]

    revenue = revenue.copy()
    cost = cost.copy()

    revenue["Date"] = (
        pd.to_datetime(revenue["Date"]).dt.strftime("%Y-%m-%d")
    )

    cost["Date"] = (
        pd.to_datetime(cost["Date"]).dt.strftime("%Y-%m-%d")
    )

    # Keep only required columns to avoid duplicate column names
    revenue = revenue[
        keys + ["DAU", "Revenue_USD", "Revenue_Per_User_USD"]
    ]

    cost = cost[
        keys + ["Total_Cost_USD", "API_Calls"]
    ]

    if revenue.duplicated(keys).any():
        raise ValueError("Duplicate revenue records found.")

    if cost.duplicated(keys).any():
        raise ValueError("Duplicate cost records found.")

    df = pd.merge(
        revenue,
        cost,
        on=keys,
        how="inner",
        validate="one_to_one"
    )

    if df.empty:
        raise ValueError("No matching revenue and cost records found.")

    # Calculate profit
    df["Profit_USD"] = (
        df["Revenue_USD"] - df["Total_Cost_USD"]
    ).round(2)

    # Calculate profit margin
    df["Profit_Margin_Percent"] = (
        df["Profit_USD"]
        / df["Revenue_USD"].replace(0, pd.NA)
        * 100
    ).round(2)

    # Calculate unit economics
    df["Cost_Per_User_USD"] = (
        df["Total_Cost_USD"]
        / df["DAU"].replace(0, pd.NA)
    ).round(4)

    df["Revenue_Per_User_USD"] = (
        df["Revenue_USD"]
        / df["DAU"].replace(0, pd.NA)
    ).round(4)

    return df



def generate_account_summary(df):
    """Generate account-wise profitability summary."""

    summary = (
        df.groupby(["Provider", "Account_ID"], as_index=False)
        .agg(
            Total_Revenue_USD=("Revenue_USD", "sum"),
            Total_Cost_USD=("Total_Cost_USD", "sum"),
            Total_Profit_USD=("Profit_USD", "sum"),
            Average_Profit_Margin_Percent=(
                "Profit_Margin_Percent", "mean"
            ),
            Total_DAU=("DAU", "sum"),
            Total_API_Calls=("API_Calls", "sum")
        )
    )

    summary["Overall_Profit_Margin_Percent"] = (
        summary["Total_Profit_USD"]
        / summary["Total_Revenue_USD"].replace(0, pd.NA)
        * 100
    ).round(2)

    return summary


def main():
    print("Starting Profitability Analysis...")

    revenue, cost = load_data()

    profitability = calculate_profitability(revenue, cost)

    account_summary = generate_account_summary(profitability)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    profitability.to_csv(
        OUTPUT_FILE,
        index=False
    )

    summary_file = (
        BASE_DIR / "outputs" / "account_profitability_summary.csv"
    )

    account_summary.to_csv(
        summary_file,
        index=False
    )

    print("\nProfitability Analysis Completed!")
    print(f"Matched records: {len(profitability)}")
    print(f"Total Revenue: ${profitability['Revenue_USD'].sum():,.2f}")
    print(f"Total Cost: ${profitability['Total_Cost_USD'].sum():,.2f}")
    print(f"Total Profit: ${profitability['Profit_USD'].sum():,.2f}")

    print(f"\nDetailed report: {OUTPUT_FILE}")
    print(f"Account summary: {summary_file}")


if __name__ == "__main__":
    main()
