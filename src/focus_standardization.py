
from pathlib import Path

import pandas as pd


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"

AWS_FILE = PROCESSED_DIR / "Cleaned_aws_billing.csv"
AZURE_FILE = PROCESSED_DIR / "Cleaned_azure_billing.csv"

FOCUS_CSV_FILE = PROCESSED_DIR / "focus_standardized.csv"
FOCUS_PARQUET_FILE = PROCESSED_DIR / "focus_standardized.parquet"

REPORT_FILE = OUTPUT_DIR / "focus_standardization_report.csv"


# --------------------------------------------------
# 2. REQUIRED INPUT COLUMNS
# --------------------------------------------------

REQUIRED_COLUMNS = [
    "Date",
    "Account_ID",
    "Service",
    "Region",
    "Usage_Amount",
    "Usage_Unit",
    "Cost_USD"
]


# --------------------------------------------------
# 3. CHECK INPUT FILES
# --------------------------------------------------

def check_input_files():

    files = [AWS_FILE, AZURE_FILE]

    for file_path in files:

        if not file_path.exists():
            raise FileNotFoundError(
                f"Input file not found: {file_path}"
            )

    print("AWS and Azure input files found.")


# --------------------------------------------------
# 4. STANDARDIZE ONE PROVIDER DATASET
# --------------------------------------------------

def standardize_provider_data(file_path, provider_name):

    df = pd.read_csv(file_path)

    print(f"\nProcessing {provider_name} data...")
    print("Original records:", len(df))

    # Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"{provider_name} missing columns: {missing_columns}"
        )

    # Convert date and numeric columns
    df["Date"] = pd.to_datetime(
        df["Date"],
        errors="coerce"
    )

    df["Usage_Amount"] = pd.to_numeric(
        df["Usage_Amount"],
        errors="coerce"
    )

    df["Cost_USD"] = pd.to_numeric(
        df["Cost_USD"],
        errors="coerce"
    )

    # Remove records with invalid essential values
    df = df.dropna(
        subset=[
            "Date",
            "Account_ID",
            "Service",
            "Usage_Amount",
            "Cost_USD"
        ]
    )

    # Create standardized FOCUS-aligned columns
    standardized_df = pd.DataFrame({

        "BillingAccountId": df["Account_ID"].astype(str),

        "BillingCurrency": "USD",

        "BillingPeriodStart": df["Date"].dt.normalize(),

        "BillingPeriodEnd": (
            df["Date"].dt.normalize()
            + pd.Timedelta(days=1)
        ),

        "ChargeCategory": "Usage",

        "ChargePeriodStart": df["Date"].dt.normalize(),

        "ChargePeriodEnd": (
            df["Date"].dt.normalize()
            + pd.Timedelta(days=1)
        ),

        "EffectiveCost": df["Cost_USD"],

        "ProviderName": provider_name,

        "RegionName": df["Region"].fillna("Unknown"),

        "ServiceName": df["Service"],

        "UsageQuantity": df["Usage_Amount"],

        "UsageUnit": df["Usage_Unit"].fillna("Unknown")

    })

    print("Standardized records:", len(standardized_df))

    return standardized_df


# --------------------------------------------------
# 5. COMBINE AWS AND AZURE DATA
# --------------------------------------------------

def combine_provider_data():

    aws_df = standardize_provider_data(
        AWS_FILE,
        "AWS"
    )

    azure_df = standardize_provider_data(
        AZURE_FILE,
        "Azure"
    )

    combined_df = pd.concat(
        [aws_df, azure_df],
        ignore_index=True
    )

    print("\nAWS and Azure data combined.")

    return combined_df


# --------------------------------------------------
# 6. VALIDATE STANDARDIZED DATA
# --------------------------------------------------

def validate_standardized_data(df):

    required_focus_columns = [
        "BillingAccountId",
        "BillingCurrency",
        "BillingPeriodStart",
        "BillingPeriodEnd",
        "ChargeCategory",
        "ChargePeriodStart",
        "ChargePeriodEnd",
        "EffectiveCost",
        "ProviderName",
        "ServiceName",
        "UsageQuantity",
        "UsageUnit"
    ]

    missing_columns = [
        col for col in required_focus_columns
        if col not in df.columns
    ]

    missing_values = int(
        df[required_focus_columns]
        .isna()
        .sum()
        .sum()
    )

    duplicate_records = int(
        df.duplicated().sum()
    )

    invalid_cost_records = int(
        (df["EffectiveCost"] < 0).sum()
    )

    report = pd.DataFrame({

        "Metric": [
            "Total Records",
            "Total Columns",
            "Missing Columns",
            "Missing Values",
            "Duplicate Records",
            "Negative Cost Records"
        ],

        "Value": [
            len(df),
            len(df.columns),
            len(missing_columns),
            missing_values,
            duplicate_records,
            invalid_cost_records
        ]

    })

    print("\nFOCUS Standardization Validation")
    print(report.to_string(index=False))

    return report


# --------------------------------------------------
# 7. SAVE STANDARDIZED DATA
# --------------------------------------------------

def save_standardized_data(df, report):

    PROCESSED_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save CSV
    df.to_csv(
        FOCUS_CSV_FILE,
        index=False
    )

    # Save Parquet
    df.to_parquet(
        FOCUS_PARQUET_FILE,
        index=False,
        engine="pyarrow"
    )

    # Save validation report
    report.to_csv(
        REPORT_FILE,
        index=False
    )

    print("\nFiles saved successfully:")
    print(FOCUS_CSV_FILE)
    print(FOCUS_PARQUET_FILE)
    print(REPORT_FILE)


# --------------------------------------------------
# 8. MAIN FUNCTION
# --------------------------------------------------

def main():

    try:

        check_input_files()

        focus_df = combine_provider_data()

        report = validate_standardized_data(
            focus_df
        )

        save_standardized_data(
            focus_df,
            report
        )

        print("\nFOCUS-aligned standardization completed.")

    except Exception as error:

        print("\nError:", error)


if __name__ == "__main__":
    main()
