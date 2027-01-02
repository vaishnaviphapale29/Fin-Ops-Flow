
from services.insights_service import (
    get_daily_anomalies,
    get_anomaly_summary,
    get_top_cost_services,
    get_credit_analysis,
    get_optimization_insights
)

print("\n--- DAILY COST ANOMALIES ---")
print(get_daily_anomalies().to_string(index=False))

print("\n--- ANOMALY SUMMARY ---")
print(get_anomaly_summary())

print("\n--- TOP 10 COST SERVICES ---")
print(get_top_cost_services(10).to_string(index=False))

print("\n--- CREDIT ANALYSIS ---")
print(get_credit_analysis().to_string(index=False))

print("\n--- COST OPTIMIZATION INSIGHTS ---")
insights = get_optimization_insights()

print("\nTop Cost Services:")
print(insights["top_cost_services"].to_string(index=False))

print("\nNegative Cost Records:")
print(insights["negative_cost_records"].to_string(index=False))

print("\nCredit Summary:")
print(insights["credit_summary"].to_string(index=False))

print("\nInsights backend testing completed!")
