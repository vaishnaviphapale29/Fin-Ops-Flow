
from services.cost_analysis_service import (
    get_filter_options,
    get_filtered_summary,
    get_daily_cost_trend,
    get_charge_category_summary,
    get_provider_service_analysis
)

print("\n--- FILTER OPTIONS ---")
options = get_filter_options()
print(options)

print("\n--- OVERALL COST SUMMARY ---")
print(get_filtered_summary().to_string(index=False))

print("\n--- AWS COST SUMMARY ---")
print(
    get_filtered_summary(provider="AWS").to_string(index=False)
)

print("\n--- CHARGE CATEGORY ANALYSIS ---")
print(get_charge_category_summary().head(10).to_string(index=False))

print("\n--- TOP 10 PROVIDER SERVICES ---")
print(get_provider_service_analysis().head(10).to_string(index=False))

print("\n--- DAILY COST TREND ---")
print(get_daily_cost_trend().head(10).to_string(index=False))

print("\nCost analysis service testing completed!")
