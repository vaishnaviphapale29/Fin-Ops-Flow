
from pathlib import Path
import duckdb
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]

DATASET_PATH = BASE_DIR / "data" / "raw" / "focus_sample_100000.csv"
DATABASE_PATH = BASE_DIR / "data" / "finops.duckdb"

TABLE_NAME = "real_focus_billing"


def get_connection():
    """Connect to the main DuckDB database."""
    return duckdb.connect(str(DATABASE_PATH))


def load_real_dataset():
    """Load the complete FOCUS dataset into a separate DuckDB table."""

    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")

    con = get_connection()

    try:
        file_path = str(DATASET_PATH).replace("\\", "/").replace("'", "''")

        con.execute(f"""
            CREATE OR REPLACE TABLE {TABLE_NAME} AS
            SELECT *
            FROM read_csv_auto(
                '{file_path}',
                header = true,
                sample_size = -1,
                null_padding = true
            )
        """)

        row_count = con.execute(
            f"SELECT COUNT(*) FROM {TABLE_NAME}"
        ).fetchone()[0]

        return row_count

    finally:
        con.close()


def get_overview():
    """Return overall billing dataset metrics."""

    con = get_connection()

    try:
        return con.execute(f"""
            SELECT
                COUNT(*) AS total_records,
                COUNT(DISTINCT ProviderName) AS total_providers,
                COUNT(DISTINCT ServiceName) AS total_services,
                ROUND(SUM(BilledCost), 4) AS total_billed_cost,
                ROUND(SUM(EffectiveCost), 4) AS total_effective_cost
            FROM {TABLE_NAME}
        """).fetchdf()

    finally:
        con.close()


def get_provider_summary():
    """Return provider-wise billing cost analysis."""

    con = get_connection()

    try:
        return con.execute(f"""
            SELECT
                ProviderName,
                COUNT(*) AS total_records,
                COUNT(DISTINCT ServiceName) AS total_services,
                ROUND(SUM(BilledCost), 4) AS total_billed_cost,
                ROUND(SUM(EffectiveCost), 4) AS total_effective_cost,
                MIN(TRY_CAST(ChargePeriodStart AS TIMESTAMP))::DATE
                    AS start_date,
                MAX(TRY_CAST(ChargePeriodStart AS TIMESTAMP))::DATE
                    AS end_date
            FROM {TABLE_NAME}
            GROUP BY ProviderName
            ORDER BY total_billed_cost DESC
        """).fetchdf()

    finally:
        con.close()


def get_service_summary():
    """Return provider and service-wise cost analysis."""

    con = get_connection()

    try:
        return con.execute(f"""
            SELECT
                ProviderName,
                ServiceName,
                COUNT(*) AS total_records,
                ROUND(SUM(BilledCost), 4) AS total_billed_cost,
                ROUND(SUM(EffectiveCost), 4) AS total_effective_cost
            FROM {TABLE_NAME}
            GROUP BY ProviderName, ServiceName
            ORDER BY total_billed_cost DESC
        """).fetchdf()

    finally:
        con.close()


def get_date_summary():
    """Return billing date coverage for each provider."""

    con = get_connection()

    try:
        return con.execute(f"""
            SELECT
                ProviderName,
                MIN(TRY_CAST(ChargePeriodStart AS TIMESTAMP))::DATE
                    AS start_date,
                MAX(TRY_CAST(ChargePeriodStart AS TIMESTAMP))::DATE
                    AS end_date,
                COUNT(*) AS total_records
            FROM {TABLE_NAME}
            GROUP BY ProviderName
            ORDER BY ProviderName
        """).fetchdf()

    finally:
        con.close()
