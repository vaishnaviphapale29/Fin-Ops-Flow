
from pathlib import Path
import duckdb
import pandas as pd

# ==========================================================
# 1. PROJECT PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"

AWS_FILE = PROCESSED_DIR / "aws_billing.parquet"
AZURE_FILE = PROCESSED_DIR / "azure_billing.parquet"

DB_FILE = BASE_DIR / "data" / "finops.duckdb"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================================
# 2. REQUIRED COLUMNS
# ==========================================================

REQUIRED_COLUMNS = [
    "Date",
    "Account_ID",
    "Service",
    "Region",
    "Usage_Amount",
    "Usage_Unit",
    "Cost_USD"
]

# ==========================================================
# 3. CHECK INPUT FILES
# ==========================================================

def check_input_files():

    print("\nChecking input files...")

    files = [AWS_FILE, AZURE_FILE]

    for file in files:

        if not file.exists():
            raise FileNotFoundError(
                f"Required file not found: {file}"
            )

        print(f"Found: {file.name}")


# ==========================================================
# 4. CONNECT TO DUCKDB
# ==========================================================

def connect_database():

    connection = duckdb.connect(str(DB_FILE))

    print("\nDuckDB connected successfully!")

    return connection


# ==========================================================
# 5. VALIDATE PARQUET COLUMNS
# ==========================================================

def validate_columns(connection, file_path, provider):

    df = connection.execute(
        "SELECT * FROM read_parquet(?) LIMIT 0",
        [str(file_path)]
    ).df()

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"{provider} missing columns: {missing_columns}"
        )

    print(f"{provider} column validation successful.")


# ==========================================================
# 6. LOAD AWS AND AZURE DATA
# ==========================================================

def load_billing_data(connection):

    connection.execute("""
        CREATE OR REPLACE TABLE aws_billing AS
        SELECT *
        FROM read_parquet(?)
    """, [str(AWS_FILE)])

    connection.execute("""
        CREATE OR REPLACE TABLE azure_billing AS
        SELECT *
        FROM read_parquet(?)
    """, [str(AZURE_FILE)])

    connection.execute("""
        CREATE OR REPLACE VIEW all_billing AS

        SELECT 'AWS' AS Provider, *
        FROM aws_billing

        UNION ALL

        SELECT 'Azure' AS Provider, *
        FROM azure_billing
    """)

    print("\nAWS and Azure data loaded successfully!")


# ==========================================================
# 7. DATA VALIDATION REPORT
# ==========================================================

def generate_validation_report(connection):

    query = """
        SELECT
            Provider,

            COUNT(*) AS Total_Records,

            SUM(
                CASE WHEN Date IS NULL
                OR Account_ID IS NULL
                OR Service IS NULL
                OR Region IS NULL
                OR Usage_Amount IS NULL
                OR Usage_Unit IS NULL
                OR Cost_USD IS NULL
                THEN 1 ELSE 0 END
            ) AS Records_With_Missing_Values,

            SUM(
                CASE WHEN TRY_CAST(Date AS DATE) IS NULL
                THEN 1 ELSE 0 END
            ) AS Invalid_Date_Records,

            SUM(
                CASE WHEN TRY_CAST(Usage_Amount AS DOUBLE) < 0
                OR TRY_CAST(Cost_USD AS DOUBLE) < 0
                THEN 1 ELSE 0 END
            ) AS Negative_Value_Records

        FROM all_billing
        GROUP BY Provider
        ORDER BY Provider
    """

    report = connection.execute(query).df()

    report.to_csv(
        OUTPUT_DIR / "data_validation_report.csv",
        index=False
    )

    print("\nData Validation Report:")
    print(report.to_string(index=False))

    return report


# ==========================================================
# 8. OVERALL CLOUD COST SUMMARY
# ==========================================================

def generate_cloud_cost_summary(connection):

    query = """
        SELECT
            Provider,
            COUNT(*) AS Total_Records,
            ROUND(SUM(Cost_USD), 2) AS Total_Cost_USD,
            ROUND(AVG(Cost_USD), 2) AS Average_Cost_USD,
            ROUND(MIN(Cost_USD), 2) AS Minimum_Cost_USD,
            ROUND(MAX(Cost_USD), 2) AS Maximum_Cost_USD

        FROM all_billing

        GROUP BY Provider
        ORDER BY Total_Cost_USD DESC
    """

    report = connection.execute(query).df()

    report.to_csv(
        OUTPUT_DIR / "cloud_cost_summary.csv",
        index=False
    )

    print("\nOverall Cloud Cost Summary:")
    print(report.to_string(index=False))

    return report


# ==========================================================
# 9. DAILY CLOUD COST ANALYSIS
# ==========================================================

def generate_daily_cost_report(connection):

    query = """
        SELECT
            TRY_CAST(Date AS DATE) AS Billing_Date,
            Provider,
            ROUND(SUM(Cost_USD), 2) AS Daily_Cost_USD

        FROM all_billing

        WHERE TRY_CAST(Date AS DATE) IS NOT NULL

        GROUP BY Billing_Date, Provider
        ORDER BY Billing_Date, Provider
    """

    report = connection.execute(query).df()

    report.to_csv(
        OUTPUT_DIR / "daily_cloud_cost.csv",
        index=False
    )

    print("\nDaily Cloud Cost Analysis:")
    print(report.head(10).to_string(index=False))

    return report


# ==========================================================
# 10. ACCOUNT-WISE COST ANALYSIS
# ==========================================================

def generate_account_cost_report(connection):

    query = """
        SELECT
            Provider,
            Account_ID,
            COUNT(*) AS Total_Records,
            ROUND(SUM(Cost_USD), 2) AS Total_Cost_USD

        FROM all_billing

        GROUP BY Provider, Account_ID
        ORDER BY Total_Cost_USD DESC
    """

    report = connection.execute(query).df()

    report.to_csv(
        OUTPUT_DIR / "account_cost_summary.csv",
        index=False
    )

    print("\nAccount-wise Cost Analysis:")
    print(report.to_string(index=False))

    return report


# ==========================================================
# 11. SERVICE-WISE COST COMPARISON
# ==========================================================

def generate_service_cost_report(connection):

    query = """
        SELECT
            Provider,
            Service,
            COUNT(*) AS Total_Records,
            ROUND(SUM(Cost_USD), 2) AS Total_Cost_USD,
            ROUND(AVG(Cost_USD), 2) AS Average_Cost_USD

        FROM all_billing

        GROUP BY Provider, Service
        ORDER BY Total_Cost_USD DESC
    """

    report = connection.execute(query).df()

    report.to_csv(
        OUTPUT_DIR / "service_cost_comparison.csv",
        index=False
    )

    print("\nService-wise Cost Comparison:")
    print(report.to_string(index=False))

    return report


# ==========================================================
# 12. MAIN EXECUTION
# ==========================================================

def main():

    print("\n" + "=" * 60)
    print("FINOPSFLOW - CLOUD COST ANALYTICS ENGINE")
    print("=" * 60)

    check_input_files()

    connection = connect_database()

    try:

        validate_columns(connection, AWS_FILE, "AWS")
        validate_columns(connection, AZURE_FILE, "Azure")

        load_billing_data(connection)

        print("\nTotal Record Verification:")

        verification = connection.execute("""
            SELECT
                Provider,
                COUNT(*) AS Total_Records
            FROM all_billing
            GROUP BY Provider
            ORDER BY Provider
        """).df()

        print(verification.to_string(index=False))

        # Generate analytical reports

        generate_validation_report(connection)

        generate_cloud_cost_summary(connection)

        generate_daily_cost_report(connection)

        generate_account_cost_report(connection)

        generate_service_cost_report(connection)

        print("\n" + "=" * 60)
        print("ALL ANALYTICAL REPORTS GENERATED SUCCESSFULLY!")
        print("=" * 60)

        print(f"\nDatabase: {DB_FILE}")
        print(f"Reports Folder: {OUTPUT_DIR}")

    finally:

        connection.close()

        print("\nDuckDB connection closed.")


# ==========================================================
# 13. RUN PROJECT
# ==========================================================

if __name__ == "__main__":

    main()
