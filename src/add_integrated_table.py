import duckdb
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent
db_path = project_dir / "data" / "finops.duckdb"
csv_path = project_dir / "outputs" / "integrated_usage_cost.csv"

con = duckdb.connect(str(db_path))

con.execute("""
    CREATE OR REPLACE TABLE integrated_usage_cost AS
    SELECT *
    FROM read_csv_auto(?)
""", [str(csv_path)])

count = con.execute(
    "SELECT COUNT(*) FROM integrated_usage_cost"
).fetchone()[0]

print(f"Integrated table created successfully: {count} records")

con.close()