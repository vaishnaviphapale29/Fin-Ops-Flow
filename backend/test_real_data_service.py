
from services.real_data_service import (
    load_real_dataset,
    get_overview,
    get_provider_summary,
    get_service_summary,
    get_date_summary
)

print("\n--- LOADING REAL DATASET ---")
rows = load_real_dataset()
print(f"Successfully loaded {rows:,} records.")

print("\n--- OVERVIEW ---")
print(get_overview().to_string(index=False))

print("\n--- PROVIDER SUMMARY ---")
print(get_provider_summary().to_string(index=False))

print("\n--- TOP 10 SERVICES ---")
print(get_service_summary().head(10).to_string(index=False))

print("\n--- PROVIDER DATE COVERAGE ---")
print(get_date_summary().to_string(index=False))

print("\nReal dataset backend test completed!")
