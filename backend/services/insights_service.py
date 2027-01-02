
from pathlib import Path
import duckdb

BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = BASE_DIR / "data" / "finops.duckdb"

TABLE_NAME = "real_focus_billing"


def get_connection():
    return duckdb.connect(str(DATABASE_PATH), read_only=True)


def get_daily_anomalies():
    """
    Detect unusually high or low daily provider costs
    using the IQR statistical method.

    Providers with fewer than 7 daily observations
    are excluded from anomaly detection.
    """

    con = get_connection()

    try:
        return con.execute(f"""
            WITH daily_cost AS (
                SELECT
                    ProviderName,
                    TRY_CAST(ChargePeriodStart AS TIMESTAMP)::DATE
                        AS billing_date,
                    SUM(BilledCost) AS daily_cost
                FROM {TABLE_NAME}
                WHERE ProviderName IS NOT NULL
                GROUP BY ProviderName, billing_date
            ),

            provider_stats AS (
                SELECT
                    ProviderName,
                    COUNT(*) AS observed_days,
                    QUANTILE_CONT(daily_cost, 0.25) AS q1,
                    QUANTILE_CONT(daily_cost, 0.75) AS q3
                FROM daily_cost
                GROUP BY ProviderName
                HAVING COUNT(*) >= 7
            ),

            anomaly_results AS (
                SELECT
                    d.ProviderName,
                    d.billing_date,
                    ROUND(d.daily_cost, 4) AS daily_cost,
                    s.observed_days,
                    ROUND(s.q1, 4) AS lower_quartile,
                    ROUND(s.q3, 4) AS upper_quartile,
                    ROUND(s.q1 - 1.5 * (s.q3 - s.q1), 4)
                        AS lower_limit,
                    ROUND(s.q3 + 1.5 * (s.q3 - s.q1), 4)
                        AS upper_limit
                FROM daily_cost d
                JOIN provider_stats s
                    ON d.ProviderName = s.ProviderName
            )

            SELECT *,
                CASE
                    WHEN daily_cost > upper_limit THEN 'High Anomaly'
                    WHEN daily_cost < lower_limit THEN 'Low Anomaly'
                    ELSE 'Normal'
                END AS anomaly_status
            FROM anomaly_results
            WHERE daily_cost > upper_limit
               OR daily_cost < lower_limit
            ORDER BY ABS(daily_cost) DESC
        """).fetchdf()

    finally:
        con.close()


def get_anomaly_summary():
    """Summarize detected daily cost anomalies."""

    anomalies = get_daily_anomalies()

    if anomalies.empty:
        return {
            "total_anomalies": 0,
            "high_anomalies": 0,
            "low_anomalies": 0
        }

    return {
        "total_anomalies": len(anomalies),
        "high_anomalies": int(
            (anomalies["anomaly_status"] == "High Anomaly").sum()
        ),
        "low_anomalies": int(
            (anomalies["anomaly_status"] == "Low Anomaly").sum()
        )
    }


def get_top_cost_services(limit=10):
    """Find services with the highest positive billed cost."""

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
            WHERE ServiceName IS NOT NULL
            GROUP BY ProviderName, ServiceName
            HAVING SUM(BilledCost) > 0
            ORDER BY billed_cost DESC
            LIMIT ?
        """, [limit]).fetchdf()

    finally:
        con.close()


def get_credit_analysis():
    """Analyze billing credits and adjustments."""

    con = get_connection()

    try:
        return con.execute(f"""
            SELECT
                ProviderName,
                COUNT(*) AS credit_records,
                ROUND(SUM(BilledCost), 4) AS total_credit_billed,
                ROUND(SUM(EffectiveCost), 4) AS total_credit_effective
            FROM {TABLE_NAME}
            WHERE LOWER(TRIM(ChargeCategory)) = 'credit'
            GROUP BY ProviderName
            ORDER BY total_credit_billed
        """).fetchdf()

    finally:
        con.close()


def get_optimization_insights():
    """
    Generate data-based observations.
    These are investigation suggestions, not guaranteed savings.
    """

    con = get_connection()

    try:
        top_services = con.execute(f"""
            SELECT
                ProviderName,
                ServiceName,
                ROUND(SUM(BilledCost), 4) AS billed_cost
            FROM {TABLE_NAME}
            WHERE ServiceName IS NOT NULL
            GROUP BY ProviderName, ServiceName
            HAVING SUM(BilledCost) > 0
            ORDER BY billed_cost DESC
            LIMIT 5
        """).fetchdf()

        negative_costs = con.execute(f"""
            SELECT
                ProviderName,
                COUNT(*) AS negative_cost_records,
                ROUND(SUM(BilledCost), 4) AS negative_cost_total
            FROM {TABLE_NAME}
            WHERE BilledCost < 0
            GROUP BY ProviderName
            ORDER BY negative_cost_total
        """).fetchdf()

        credits = con.execute(f"""
            SELECT
                COUNT(*) AS credit_records,
                ROUND(SUM(BilledCost), 4) AS credit_total
            FROM {TABLE_NAME}
            WHERE LOWER(TRIM(ChargeCategory)) = 'credit'
        """).fetchdf()

        return {
            "top_cost_services": top_services,
            "negative_cost_records": negative_costs,
            "credit_summary": credits
        }

    finally:
        con.close()
