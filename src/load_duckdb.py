
from pathlib import Path
import duckdb
import pandas as pd

# --------------------------------------------------
# 1. Project Paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"

AWS_FILE = PROCESSED_DIR / "aws_billing.parquet"
AZURE_FILE = PROCESSED_DIR / "azure_billing.parquet"

DB_FILE = BASE_DIR / "data" / "finops.duckdb"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. Check Parquet Files
# --------------------------------------------------

for file in [AWS_FILE, AZURE_FILE]:
    if not file.exists():
        raise FileNotFoundError(f"File not found: {file}")

# --------------------------------------------------
# 3. Connect to DuckDB
# --------------------------------------------------

connection = duckdb.connect(str(DB_FILE))

print("\nDuckDB database connected successfully!")

# --------------------------------------------------
# 4. Load AWS and Azure Data
# --------------------------------------------------

connection.execute(
    "CREATE OR REPLACE TABLE aws_billing AS "
    "SELECT * FROM read_parquet(?)",
    [str(AWS_FILE)]
)

connection.execute(
    "CREATE OR REPLACE TABLE azure_billing AS "
    "SELECT * FROM read_parquet(?)",
    [str(AZURE_FILE)]
)

print("AWS and Azure data loaded successfully!")

# --------------------------------------------------
# 5. Create Combined Billing View
# --------------------------------------------------

connection.execute("""
    CREATE OR REPLACE VIEW all_billing AS

    SELECT 'AWS' AS Provider, * FROM aws_billing

    UNION ALL

    SELECT 'Azure' AS Provider, * FROM azure_billing
""")

# --------------------------------------------------
# 6. Verify Records
# --------------------------------------------------

record_count = connection.execute("""
    SELECT Provider, COUNT(*) AS Total_Records
    FROM all_billing
    GROUP BY Provider
""").df()

print("\nRecord Verification:")
print(record_count.to_string(index=False))

# --------------------------------------------------
# 7. Cloud Cost Analysis
# --------------------------------------------------

cost_summary = connection.execute("""
    SELECT
        Provider,
        Service,
        COUNT(*) AS Total_Records,
        ROUND(SUM(Cost_USD), 2) AS Total_Cost_USD
    FROM all_billing
    GROUP BY Provider, Service
    ORDER BY Total_Cost_USD DESC
""").df()

print("\nCloud Cost Summary:")
print(cost_summary.to_string(index=False))

# --------------------------------------------------
# 8. Save Analysis Report
# --------------------------------------------------

report_file = OUTPUT_DIR / "cloud_cost_summary.csv"

cost_summary.to_csv(report_file, index=False)

print(f"\nReport saved at: {report_file}")
print(f"Database saved at: {DB_FILE}")

# --------------------------------------------------
# 9. Close Connection
# --------------------------------------------------

connection.close()

print("\nDuckDB processing completed successfully!")
