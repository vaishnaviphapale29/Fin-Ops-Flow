
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# =====================================================
# 1. PROJECT PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

OUTPUT_DIR = BASE_DIR / "outputs"
VISUALIZATION_DIR = OUTPUT_DIR / "visualizations"

VISUALIZATION_DIR.mkdir(parents=True, exist_ok=True)

# =====================================================
# 2. LOAD ANALYTICAL REPORTS
# =====================================================

def load_reports():

    files = {
        "cloud": OUTPUT_DIR / "cloud_cost_summary.csv",
        "daily": OUTPUT_DIR / "daily_cloud_cost.csv",
        "service": OUTPUT_DIR / "service_cost_comparison.csv",
        "account": OUTPUT_DIR / "account_cost_summary.csv"
    }

    for name, file_path in files.items():

        if not file_path.exists():
            raise FileNotFoundError(
                f"Required report not found: {file_path}"
            )

    cloud_df = pd.read_csv(files["cloud"])
    daily_df = pd.read_csv(files["daily"])
    service_df = pd.read_csv(files["service"])
    account_df = pd.read_csv(files["account"])

    print("\nAll analytical reports loaded successfully!")

    return cloud_df, daily_df, service_df, account_df


# =====================================================
# 3. AWS VS AZURE COST COMPARISON
# =====================================================

def plot_provider_cost(cloud_df):

    plt.figure(figsize=(9, 5))

    plt.bar(
        cloud_df["Provider"],
        cloud_df["Total_Cost_USD"]
    )

    plt.title("AWS vs Azure Total Cloud Cost")
    plt.xlabel("Cloud Provider")
    plt.ylabel("Total Cost (USD)")
    plt.grid(axis="y", alpha=0.3)

    for i, value in enumerate(cloud_df["Total_Cost_USD"]):

        plt.text(
            i,
            value,
            f"${value:,.2f}",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    file_path = VISUALIZATION_DIR / "provider_cost_comparison.png"

    plt.savefig(file_path, dpi=300, bbox_inches="tight")

    print(f"Saved: {file_path}")

    plt.show()
    plt.close()


# =====================================================
# 4. DAILY CLOUD SPENDING TREND
# =====================================================

def plot_daily_cost(daily_df):

    daily_df["Billing_Date"] = pd.to_datetime(
        daily_df["Billing_Date"],
        errors="coerce"
    )

    daily_df = daily_df.dropna(
        subset=["Billing_Date"]
    )

    daily_summary = daily_df.pivot_table(
        index="Billing_Date",
        columns="Provider",
        values="Daily_Cost_USD",
        aggfunc="sum"
    ).sort_index()

    plt.figure(figsize=(12, 6))

    for provider in daily_summary.columns:

        plt.plot(
            daily_summary.index,
            daily_summary[provider],
            marker="o",
            markersize=3,
            label=provider
        )

    plt.title("Daily Cloud Spending Trend")
    plt.xlabel("Billing Date")
    plt.ylabel("Daily Cost (USD)")
    plt.legend(title="Provider")
    plt.xticks(rotation=45)
    plt.grid(alpha=0.3)

    plt.tight_layout()

    file_path = VISUALIZATION_DIR / "daily_cloud_cost_trend.png"

    plt.savefig(file_path, dpi=300, bbox_inches="tight")

    print(f"Saved: {file_path}")

    plt.show()
    plt.close()


# =====================================================
# 5. SERVICE-WISE CLOUD COST ANALYSIS
# =====================================================

def plot_service_cost(service_df):

    service_df = service_df.sort_values(
        by="Total_Cost_USD",
        ascending=True
    )

    plt.figure(figsize=(11, 7))

    plt.barh(
        service_df["Service"],
        service_df["Total_Cost_USD"]
    )

    plt.title("Service-wise Cloud Cost Analysis")
    plt.xlabel("Total Cost (USD)")
    plt.ylabel("Cloud Services")
    plt.grid(axis="x", alpha=0.3)

    plt.tight_layout()

    file_path = VISUALIZATION_DIR / "service_cost_analysis.png"

    plt.savefig(file_path, dpi=300, bbox_inches="tight")

    print(f"Saved: {file_path}")

    plt.show()
    plt.close()


# =====================================================
# 6. ACCOUNT-WISE CLOUD COST ANALYSIS
# =====================================================

def plot_account_cost(account_df):

    account_df = account_df.sort_values(
        by="Total_Cost_USD",
        ascending=True
    )

    account_labels = (
        account_df["Provider"].astype(str)
        + " - "
        + account_df["Account_ID"].astype(str)
    )

    plt.figure(figsize=(10, 6))

    plt.barh(
        account_labels,
        account_df["Total_Cost_USD"]
    )

    plt.title("Account-wise Cloud Cost Analysis")
    plt.xlabel("Total Cost (USD)")
    plt.ylabel("Cloud Accounts")
    plt.grid(axis="x", alpha=0.3)

    plt.tight_layout()

    file_path = VISUALIZATION_DIR / "account_cost_analysis.png"

    plt.savefig(file_path, dpi=300, bbox_inches="tight")

    print(f"Saved: {file_path}")

    plt.show()
    plt.close()


# =====================================================
# 7. MAIN FUNCTION
# =====================================================

def main():

    print("\n" + "=" * 55)
    print("FINOPSFLOW - CLOUD COST VISUALIZATION")
    print("=" * 55)

    cloud_df, daily_df, service_df, account_df = load_reports()

    print("\nGenerating visualizations...")

    plot_provider_cost(cloud_df)

    plot_daily_cost(daily_df)

    plot_service_cost(service_df)

    plot_account_cost(account_df)

    print("\n" + "=" * 55)
    print("ALL VISUALIZATIONS GENERATED SUCCESSFULLY!")
    print("=" * 55)

    print(f"\nVisualization Folder: {VISUALIZATION_DIR}")


# =====================================================
# 8. EXECUTION
# =====================================================

if __name__ == "__main__":

    main()
