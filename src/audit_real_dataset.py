from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "raw" / "focus_sample_100000.csv"
OUTPUT_DIR = BASE_DIR / "outputs" / "real_data_audit"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("\nLoading real dataset...")
df = pd.read_csv(DATA_FILE, low_memory=False)

print("\n========== DATASET OVERVIEW ==========")
print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]}")

print("\n========== COLUMN DETAILS ==========")
column_report = pd.DataFrame({
    "Column": df.columns,
    "Data_Type": df.dtypes.astype(str).values,
    "Missing_Count": df.isna().sum().values,
    "Missing_Percentage": (df.isna().mean() * 100).round(2).values,
    "Unique_Values": df.nunique(dropna=True).values
})
print(column_report.to_string(index=False))
column_report.to_csv(OUTPUT_DIR / "column_quality_report.csv", index=False)

print("\n========== DUPLICATE CHECK ==========")
duplicates = int(df.duplicated().sum())
print(f"Exact duplicate rows: {duplicates:,}")

print("\n========== PROVIDER ANALYSIS ==========")
provider_candidates = ["ProviderName", "Provider", "CloudProvider"]

provider_col = next(
    (col for col in provider_candidates if col in df.columns),
    None
)

if provider_col:
    provider_report = (
        df[provider_col]
        .fillna("Missing")
        .value_counts()
        .rename_axis("Provider")
        .reset_index(name="Record_Count")
    )
    provider_report["Percentage"] = (
        provider_report["Record_Count"] / len(df) * 100
    ).round(2)
    print(provider_report.to_string(index=False))
    provider_report.to_csv(
        OUTPUT_DIR / "provider_summary.csv", index=False
    )
else:
    print("Provider column not identified. Check column_quality_report.csv")

print("\n========== NUMERIC SUMMARY ==========")
numeric_report = df.describe(include="number").T
print(numeric_report.to_string())
numeric_report.to_csv(OUTPUT_DIR / "numeric_summary.csv")

print("\n========== SAMPLE RECORDS ==========")
print(df.head(5).to_string(index=False))

print("\n========== AUDIT COMPLETED ==========")
print(f"Reports saved in: {OUTPUT_DIR}")
