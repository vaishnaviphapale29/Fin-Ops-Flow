
from pathlib import Path
import pandas as pd
import pyarrow

# ---------------------------------
# 1. Project Folder Configuration
# ---------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------
# 2. CSV to Parquet Conversion
# ---------------------------------

def convert_to_parquet(file_name, provider_name):

    input_file = PROCESSED_DIR / file_name

    if not input_file.exists():
        raise FileNotFoundError(
            f"Cleaned CSV file not found: {input_file}"
        )

    print("\n" + "=" * 50)
    print(f"Converting {provider_name} Data")
    print("=" * 50)

    # Read cleaned CSV
    df = pd.read_csv(input_file)

    print("Original Records:", len(df))

    # Create Parquet output path
    output_file = (
        PROCESSED_DIR /
        f"{provider_name.lower()}_billing.parquet"
    )

    # Save data in Parquet format
    df.to_parquet(
        output_file,
        engine="pyarrow",
        compression="snappy",
        index=False
    )

    # Read Parquet file for verification
    parquet_df = pd.read_parquet(
        output_file,
        engine="pyarrow"
    )

    print("Parquet Records:", len(parquet_df))
    print("Columns:", list(parquet_df.columns))
    print("File Size:", round(output_file.stat().st_size / 1024, 2), "KB")
    print("Saved At:", output_file)

    return {
        "Provider": provider_name,
        "CSV_Records": len(df),
        "Parquet_Records": len(parquet_df),
        "Conversion_Status": "Success"
    }


# ---------------------------------
# 3. Convert AWS and Azure Data
# ---------------------------------

aws_result = convert_to_parquet(
    "cleaned_aws_billing.csv",
    "AWS"
)

azure_result = convert_to_parquet(
    "cleaned_azure_billing.csv",
    "Azure"
)


# ---------------------------------
# 4. Display Conversion Summary
# ---------------------------------

conversion_report = pd.DataFrame([
    aws_result,
    azure_result
])

print("\nConversion Summary:")
print(conversion_report.to_string(index=False))
