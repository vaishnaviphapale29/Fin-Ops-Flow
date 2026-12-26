
from pathlib import Path
import duckdb
import pandas as pd

# ==========================================================
# 1. PROJECT PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "outputs"

DAU_FILE = RAW_DIR / "dau_data.csv"
API_FILE = RAW_DIR / "api_calls_data.csv"

DB_FILE = BASE_DIR / "data" / "finops.duckdb"
OUTPUT_FILE = OUTPUT_DIR / "integrated_usage_cost.csv"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================================
# 2. REQUIRED COLUMNS
# ==========================================================

DAU_COLUMNS = ["Date", "Account_ID", "DAU"]
API_COLUMNS = ["Date", "Account_ID", "API_Calls"]


# ==========================================================
# 3. CHECK INPUT FILES
# ==========================================================

def check_input_files():

    print("\nChecking input files...")

    for file in [DAU_FILE, API_FILE, DB_FILE]:

        if not file.exists():
            raise FileNotFoundError(
                f"Required file not found: {file}"
            )

        print(f"Found: {file.name}")


# ==========================================================
# 4. LOAD AND VALIDATE TELEMETRY DATA
# ==========================================================

def load_telemetry_data():

    dau = pd.read_csv(DAU_FILE)
    api = pd.read_csv(API_FILE)

    # Check required columns

    missing_dau = [
        col for col in DAU_COLUMNS
        if col not in dau.columns
    ]

    missing_api = [
        col for col in API_COLUMNS
        if col not in api.columns
    ]

    if missing_dau:
        raise ValueError(
            f"DAU dataset missing columns: {missing_dau}"
        )

    if missing_api:
        raise ValueError(
            f"API dataset missing columns: {missing_api}"
        )

    # Standardize data types

    for df in [dau, api]:

        df["Date"] = pd.to_datetime(
            df["Date"], errors="coerce"
        ).dt.normalize()

        df["Account_ID"] = (
            df["Account_ID"].astype("string").str.strip()
        )

    dau["DAU"] = pd.to_numeric(
        dau["DAU"], errors="coerce"
    )

    api["API_Calls"] = pd.to_numeric(
        api["API_Calls"], errors="coerce"
    )

    # Check missing values

    if dau[DAU_COLUMNS].isnull().any().any():
        raise ValueError(
            "DAU dataset contains missing or invalid values."
        )

    if api[API_COLUMNS].isnull().any().any():
        raise ValueError(
            "API dataset contains missing or invalid values."
        )

    # Check negative values

    if (dau["DAU"] < 0).any():
        raise ValueError("DAU cannot contain negative values.")

    if (api["API_Calls"] < 0).any():
        raise ValueError("API Calls cannot contain negative values.")

    # Check duplicate date and account combinations

    if dau.duplicated(["Date", "Account_ID"]).any():
        raise ValueError(
            "Duplicate Date and Account_ID found in DAU data."
        )

    if api.duplicated(["Date", "Account_ID"]).any():
        raise ValueError(
            "Duplicate Date and Account_ID found in API data."
        )

    # Check DAU and API keys match

    dau_keys = dau[["Date", "Account_ID"]]
    api_keys = api[["Date", "Account_ID"]]

    key_check = dau_keys.merge(
        api_keys,
        on=["Date", "Account_ID"],
        how="outer",
        indicator=True
    )

    unmatched = key_check["_merge"] != "both"

    if unmatched.any():
        raise ValueError(
            "DAU and API datasets have unmatched Date/Account_ID records."
        )

    print("\nDAU and API data validation successful!")

    return dau, api


# ==========================================================
# 5. CONNECT TO EXISTING DUCKDB
# ==========================================================

def connect_database():

    connection = duckdb.connect(str(DB_FILE))

    print("\nExisting DuckDB database connected!")

    return connection


# ==========================================================
# 6. LOAD TELEMETRY TABLES INTO DUCKDB
# ==========================================================

def load_telemetry_tables(connection, dau, api):

    connection.register("dau_input", dau)
    connection.register("api_input", api)

    connection.execute("""
        CREATE OR REPLACE TABLE dau_data AS
        SELECT
            CAST(Date AS DATE) AS Date,
            Account_ID,
            CAST(DAU AS BIGINT) AS DAU
        FROM dau_input
    """)

    connection.execute("""
        CREATE OR REPLACE TABLE api_calls_data AS
        SELECT
            CAST(Date AS DATE) AS Date,
            Account_ID,
            CAST(API_Calls AS BIGINT) AS API_Calls
        FROM api_input
    """)

    connection.unregister("dau_input")
    connection.unregister("api_input")

    print("\nDAU and API Calls tables loaded successfully!")


# ==========================================================
# 7. CHECK ACCOUNT ID UNIQUENESS ACROSS PROVIDERS
# ==========================================================

def validate_account_mapping(connection):

    collisions = connection.execute("""
        SELECT
            Account_ID,
            COUNT(DISTINCT Provider) AS Provider_Count
        FROM all_billing
        GROUP BY Account_ID
        HAVING COUNT(DISTINCT Provider) > 1
    """).df()

    if not collisions.empty:
        raise ValueError(
            "Some Account_ID values exist in both AWS and Azure. "
            "Add Provider to the DAU and API datasets before joining."
        )

    print("\nAccount ID mapping validation successful!")


# ==========================================================
# 8. GENERATE INTEGRATED UNIT ECONOMICS DATA
# ==========================================================

def generate_integrated_data(connection):

    query = """
        CREATE OR REPLACE TABLE integrated_usage_cost AS

        WITH daily_billing AS (

            SELECT
                CAST(Date AS DATE) AS Date,
                Provider,
                Account_ID,
                ROUND(SUM(Cost_USD), 2) AS Total_Cost_USD

            FROM all_billing

            WHERE TRY_CAST(Date AS DATE) IS NOT NULL

            GROUP BY
                CAST(Date AS DATE),
                Provider,
                Account_ID
        )

        SELECT
            b.Date,
            b.Provider,
            b.Account_ID,
            b.Total_Cost_USD,
            d.DAU,
            a.API_Calls,

            ROUND(
                b.Total_Cost_USD / NULLIF(d.DAU, 0),
                4
            ) AS Cost_Per_User_USD,

            ROUND(
                b.Total_Cost_USD / NULLIF(a.API_Calls, 0),
                6
            ) AS Cost_Per_API_Call_USD

        FROM daily_billing b

        LEFT JOIN dau_data d
            ON b.Date = d.Date
            AND b.Account_ID = d.Account_ID

        LEFT JOIN api_calls_data a
            ON b.Date = a.Date
            AND b.Account_ID = a.Account_ID
    """

    connection.execute(query)

    print("\nIntegrated usage and cost table generated!")


# ==========================================================
# 9. VALIDATION AND EXPORT
# ==========================================================

def validate_and_export(connection):

    report = connection.execute("""
        SELECT
            COUNT(*) AS Total_Records,

            COUNT(DISTINCT Account_ID) AS Unique_Accounts,

            SUM(Total_Cost_USD) AS Total_Cloud_Cost_USD,

            SUM(
                CASE WHEN DAU IS NULL THEN 1 ELSE 0 END
            ) AS Missing_DAU_Records,

            SUM(
                CASE WHEN API_Calls IS NULL THEN 1 ELSE 0 END
            ) AS Missing_API_Records

        FROM integrated_usage_cost
    """).df()

    print("\nIntegration Validation Report:")
    print(report.to_string(index=False))

    # Export integrated dataset

    result = connection.execute("""
        SELECT *
        FROM integrated_usage_cost
        ORDER BY Date, Provider, Account_ID
    """).df()

    result.to_csv(OUTPUT_FILE, index=False)

    print("\nIntegrated Dataset Preview:")
    print(result.head(10).to_string(index=False))

    print(f"\nCSV saved: {OUTPUT_FILE}")

    return result


# ==========================================================
# 10. MAIN EXECUTION
# ==========================================================

def main():

    print("\n" + "=" * 60)
    print("FINOPSFLOW - DAY 10 DATA INTEGRATION")
    print("=" * 60)

    check_input_files()

    dau, api = load_telemetry_data()

    connection = connect_database()

    try:

        # Verify existing billing view

        connection.execute("""
            SELECT * FROM all_billing LIMIT 0
        """)

        print("\nExisting billing data verified!")

        validate_account_mapping(connection)

        load_telemetry_tables(
            connection, dau, api
        )

        generate_integrated_data(connection)

        validate_and_export(connection)

        print("\n" + "=" * 60)
        print("DAY 10 INTEGRATION COMPLETED SUCCESSFULLY!")
        print("=" * 60)

        print(f"\nDatabase: {DB_FILE}")
        print(f"Output: {OUTPUT_FILE}")

    finally:

        connection.close()

        print("\nDuckDB connection closed.")


# ==========================================================
# 11. RUN PROJECT
# ==========================================================

if __name__ == "__main__":
    main()
