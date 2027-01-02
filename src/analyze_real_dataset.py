from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data/raw/focus_sample_100000.csv"
OUT = BASE_DIR / "outputs/real_data_audit"
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_FILE, low_memory=False)

# 1. Provider-wise analysis
provider = df.groupby(
    ["ProviderName", "BillingCurrency"], dropna=False
).agg(
    Records=("Id", "count"),
    Billed_Cost=("BilledCost", "sum"),
    Effective_Cost=("EffectiveCost", "sum"),
    Services=("ServiceName", "nunique")
).reset_index()

provider.to_csv(OUT / "provider_cost_analysis.csv", index=False)

# 2. Provider and service-wise analysis
service = df.groupby(
    ["ProviderName", "ServiceName"], dropna=False
).agg(
    Records=("Id", "count"),
    Billed_Cost=("BilledCost", "sum"),
    Effective_Cost=("EffectiveCost", "sum")
).reset_index()

service = service.sort_values(
    ["ProviderName", "Billed_Cost"],
    ascending=[True, False]
)

service.to_csv(OUT / "provider_service_analysis.csv", index=False)

# 3. Charge category analysis
category = df.groupby(
    ["ProviderName", "ChargeCategory"], dropna=False
).agg(
    Records=("Id", "count"),
    Billed_Cost=("BilledCost", "sum")
).reset_index()

category.to_csv(OUT / "charge_category_analysis.csv", index=False)

# 4. Date range
df["ChargePeriodStart"] = pd.to_datetime(
    df["ChargePeriodStart"], errors="coerce"
)

date_report = df.groupby("ProviderName").agg(
    Start_Date=("ChargePeriodStart", "min"),
    End_Date=("ChargePeriodStart", "max"),
    Valid_Dates=("ChargePeriodStart", "count")
).reset_index()

date_report.to_csv(OUT / "provider_date_range.csv", index=False)

print("\n===== PROVIDER COST ANALYSIS =====")
print(provider.to_string(index=False))

print("\n===== TOP SERVICES BY PROVIDER =====")
print(service.groupby("ProviderName").head(5).to_string(index=False))

print("\n===== CHARGE CATEGORY ANALYSIS =====")
print(category.to_string(index=False))

print("\n===== PROVIDER DATE RANGE =====")
print(date_report.to_string(index=False))

print("\nAll analysis reports saved successfully!")
