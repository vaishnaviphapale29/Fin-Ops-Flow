
from pathlib import Path
import duckdb

BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = BASE_DIR / "data" / "finops.duckdb"

TABLE_NAME = "real_focus_billing"


def get_connection():
    return duckdb.connect(str(DATABASE_PATH), read_only=True)


def build_filters(provider=None, start_date=None, end_date=None,
                  category=None):

    conditions = []
    params = []

    if provider and provider != "All":
        conditions.append("ProviderName = ?")
        params.append(provider)

    if start_date:
        conditions.append(
            "TRY_CAST(ChargePeriodStart AS TIMESTAMP)::DATE >= ?"
        )
        params.append(str(start_date))

    if end_date:
        conditions.append(
            "TRY_CAST(ChargePeriodStart AS TIMESTAMP)::DATE <= ?"
        )
        params.append(str(end_date))

    if category and category != "All":
        conditions.append("ChargeCategory = ?")
        params.append(category)

    where_clause = (
        "WHERE " + " AND ".join(conditions)
        if conditions else ""
    )

    return where_clause, params


def get_filter_options():
    """Get available providers, categories and date range."""

    con = get_connection()

    try:
        providers = con.execute(f"""
            SELECT DISTINCT ProviderName
            FROM {TABLE_NAME}
            WHERE ProviderName IS NOT NULL
            ORDER BY ProviderName
        """).fetchdf()["ProviderName"].tolist()

        categories = con.execute(f"""
            SELECT DISTINCT ChargeCategory
            FROM {TABLE_NAME}
            WHERE ChargeCategory IS NOT NULL
            ORDER BY ChargeCategory
        """).fetchdf()["ChargeCategory"].tolist()

        dates = con.execute(f"""
            SELECT
                MIN(TRY_CAST(ChargePeriodStart AS TIMESTAMP))::DATE,
                MAX(TRY_CAST(ChargePeriodStart AS TIMESTAMP))::DATE
            FROM {TABLE_NAME}
        """).fetchone()

        return {
            "providers": ["All"] + providers,
            "categories": ["All"] + categories,
            "start_date": dates[0],
            "end_date": dates[1]
        }

    finally:
        con.close()


def get_filtered_summary(provider=None, start_date=None,
                         end_date=None, category=None):
    """Calculate KPIs using selected filters."""

    where, params = build_filters(
        provider, start_date, end_date, category
    )

    con = get_connection()

    try:
        return con.execute(f"""
            SELECT
                COUNT(*) AS total_records,
                ROUND(SUM(BilledCost), 4) AS total_billed_cost,
                ROUND(SUM(EffectiveCost), 4) AS total_effective_cost,
                COUNT(DISTINCT ServiceName) AS total_services,
                COUNT(DISTINCT ProviderName) AS total_providers
            FROM {TABLE_NAME}
            {where}
        """, params).fetchdf()

    finally:
        con.close()


def get_daily_cost_trend(provider=None, start_date=None,
                         end_date=None, category=None):
    """Get daily billing cost trend."""

    where, params = build_filters(
        provider, start_date, end_date, category
    )

    con = get_connection()

    try:
        return con.execute(f"""
            SELECT
                TRY_CAST(ChargePeriodStart AS TIMESTAMP)::DATE AS billing_date,
                ProviderName,
                ROUND(SUM(BilledCost), 4) AS billed_cost,
                ROUND(SUM(EffectiveCost), 4) AS effective_cost
            FROM {TABLE_NAME}
            {where}
            GROUP BY billing_date, ProviderName
            ORDER BY billing_date, ProviderName
        """, params).fetchdf()

    finally:
        con.close()


def get_charge_category_summary(provider=None, start_date=None,
                                end_date=None, category=None):
    """Get cost breakdown by charge category."""

    where, params = build_filters(
        provider, start_date, end_date, category
    )

    con = get_connection()

    try:
        return con.execute(f"""
            SELECT
                ChargeCategory,
                COUNT(*) AS total_records,
                ROUND(SUM(BilledCost), 4) AS billed_cost,
                ROUND(SUM(EffectiveCost), 4) AS effective_cost
            FROM {TABLE_NAME}
            {where}
            GROUP BY ChargeCategory
            ORDER BY billed_cost DESC
        """, params).fetchdf()

    finally:
        con.close()


def get_provider_service_analysis(provider=None, start_date=None,
                                  end_date=None, category=None):
    """Get provider-wise service cost breakdown."""

    where, params = build_filters(
        provider, start_date, end_date, category
    )

    con = get_connection()

    try:
        return con.execute(f"""
            SELECT
                ProviderName,
                ServiceName,
                COUNT(*) AS total_records,
                ROUND(SUM(BilledCost), 4) AS billed_cost,
                ROUND(SUM(EffectiveCost), 4) AS effective_cost
            FROM {TABLE_NAME}
            {where}
            GROUP BY ProviderName, ServiceName
            ORDER BY billed_cost DESC
        """, params).fetchdf()

    finally:
        con.close()
