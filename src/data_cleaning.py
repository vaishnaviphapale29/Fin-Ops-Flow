from pathlib import Path
import pandas as pd

#-------------------------------------------------------------
# 1. Project Paths
#-------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

#-------------------------------------------------------------
# Data Cleaning Function
#-------------------------------------------------------------

def clean_billing_data(file_path, provider_name):
    print(f"\n{'=' * 50}")
    print(f"Cleaning{provider_name}Billing Data")
    print(f"\n{'=' * 50}")

    # Read raw csv
    df = pd.read_csv(file_path)

    original_rows = len(df)
    print(f"Original Records : {original_rows}")

    # Standardize column names
    df.columns = df.columns.str.strip()

    # Required columns
    required_columns = [
        "Date",
        "Account_ID",
        "Service",
        "Region",
        "Usage_Amount",
        "Usage_Unit",
        "Cost_USD"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns in {provider_name}: {missing_columns}"
        )

    # Keep required columns in a consistent order
    df = df[required_columns].copy()

    # Remove extra spaces from text columns
    text_columns = [
        "Account_ID",
        "Service",
        "Region",
        "Usage_Unit"
    ]

    for col in text_columns:
        df[col] = df[col].astype("string").str.strip()

    # Convert date columns 
    df["Usage_Amount"] = pd.to_numeric(
        df["Usage_Amount"],
        errors="coerce"
    )

    df["Cost_USD"] = pd.to_numeric(
        df["Cost_USD"],
        errors="coerce"
    )

    # Count missing values before handling
    missing_before = int(df.isnull().sum().sum())

    # Remove records missing essential information
    essential_columns = [
        "Date",
        "Account_ID",
        "Service",
        "Usage_Amount",
        "Cost_USD"
    ]

    df = df.dropna(subset=essential_columns).copy()

    # Fill optinal missing values
    df["Region"] = df["Region"].fillna("Unknow")
    df["Usage_Unit"] = df["Usage_Unit"].fillna("Unknow")

    # Remove duplicate records
    duplicates_removed = int(df.duplicated().sum())
    df = df.drop_duplicates().copy()

    # Remove invalid negative usage and cost
    invalid_records = int(
        ((df["Usage_Amount"] < 0) | (df["Cost_USD"] < 0)).sum()
    )

    df = df[
        (df["Usage_Amount"] >= 0) &
        (df["Cost_USD"] >= 0 )
    ].copy()

    # Reset index
    df = df.reset_index(drop=True)

    # Save cleaned dataset
    output_file = (
        PROCESSED_DIR / 
        f"Cleaned_{provider_name.lower()}_billing.csv"
    )
    
    # Save CSV file
    df.to_csv(output_file, index=False)

    # Create quality report
    report = {
        "Provider": provider_name,
        "Original_Records": original_rows,
        "Missing_Values_Before": missing_before,
        "Duplicates_Removed": duplicates_removed,
        "Invalid_Records_Removed": invalid_records,
        "Final_Records": len(df),
        "Records_Removed": original_rows - len(df),
        "Total_Cost_USD": round(df["Cost_USD"].sum(), 2),
        "Missing_Values_After": int(df.isnull().sum().sum())
    }

    print(f"\n Cleaned file saved at : {output_file}")

    return report

#-------------------------------------------------------------
# 3. Process AWS and AZURE data
#-------------------------------------------------------------

aws_report = clean_billing_data(
    RAW_DIR / "aws_billing.csv",
    "AWS"
)

azure_report = clean_billing_data(
    RAW_DIR / "azure_billing.csv",
    "Azure"
)

#-------------------------------------------------------------
# Save data quality report
#-------------------------------------------------------------

quality_report = pd.DataFrame([
    aws_report,
    azure_report
])

report_path = OUTPUT_DIR / "data_quality_report.csv"
quality_report.to_csv(report_path, index=False)

print("\n" + "=" * 50)
print("Data cleaning completed successfully")
print("=" * 50)

print("\n Final data quality report : ")
print(quality_report.to_string(index=False))

print(f"\n Report saved at : {report_path}")