import duckdb
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent

db_path = project_dir / "data" / "finops.duckdb"
csv_path = project_dir / "outputs" / "anomaly_detection_results.csv"

con = duckdb.connect(str(db_path))

con.execute("""
    CREATE OR REPLACE TABLE anomaly_detection_results AS
    SELECT *
    FROM read_csv_auto(?)
""", [str(csv_path)])

count = con.execute(
    "SELECT COUNT(*) FROM anomaly_detection_results"
).fetchone()[0]

print(f"Anomaly table created: {count} records")

con.close()