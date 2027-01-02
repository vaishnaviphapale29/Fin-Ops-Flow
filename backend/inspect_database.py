import duckdb

con = duckdb.connect("data/finops.duckdb", read_only=True)

for table in ["all_billing", "anomaly_detection_results"]:
    print(f"\n--- {table} ---")
    print(con.execute(
        f"DESCRIBE SELECT * FROM {table}"
    ).fetchdf().to_string(index=False))

    print("\nSample records:")
    print(con.execute(
        f"SELECT * FROM {table} LIMIT 2"
    ).fetchdf().to_string(index=False))

con.close()
