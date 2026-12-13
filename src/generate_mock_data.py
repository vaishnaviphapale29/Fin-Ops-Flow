
from pathlib import Path
import pandas as pd
import numpy as np

# --------------------------------
# 1. Project Folder Configuration
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

RAW_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------
# 2. Random Data Generator
# --------------------------------

rng = np.random.default_rng(42)

dates = pd.date_range(
    start="2026-11-01",
    periods=30,
    freq="D"
)

# --------------------------------
# 3. AWS Mock Billing Data
# --------------------------------

aws_data = pd.DataFrame({
    "Date": rng.choice(dates, 100),
    "Account_ID": rng.choice(
        ["AWS001", "AWS002", "AWS003"], 100
    ),
    "Service": rng.choice(
        ["EC2", "S3", "RDS", "Lambda"], 100
    ),
    "Region": rng.choice(
        ["us-east-1", "us-west-2", "ap-south-1"], 100
    ),
    "Usage_Amount": rng.uniform(1, 100, 100).round(2),
    "Usage_Unit": rng.choice(
        ["Hours", "GB", "Requests"], 100
    ),
    "Cost_USD": rng.uniform(5, 500, 100).round(2)
})

# --------------------------------
# 4. Azure Mock Billing Data
# --------------------------------

azure_data = pd.DataFrame({
    "Date": rng.choice(dates, 100),
    "Account_ID": rng.choice(
        ["AZ001", "AZ002", "AZ003"], 100
    ),
    "Service": rng.choice(
        [
            "Virtual Machines",
            "Blob Storage",
            "SQL Database",
            "Azure Functions"
        ],
        100
    ),
    "Region": rng.choice(
        ["East US", "West Europe", "Central India"], 100
    ),
    "Usage_Amount": rng.uniform(1, 100, 100).round(2),
    "Usage_Unit": rng.choice(
        ["Hours", "GB", "Requests"], 100
    ),
    "Cost_USD": rng.uniform(5, 500, 100).round(2)
})

# --------------------------------
# 5. Date Formatting
# --------------------------------

aws_data["Date"] = pd.to_datetime(
    aws_data["Date"]
).dt.strftime("%Y-%m-%d")

azure_data["Date"] = pd.to_datetime(
    azure_data["Date"]
).dt.strftime("%Y-%m-%d")

# --------------------------------
# 6. Save CSV Files
# --------------------------------

aws_path = RAW_DIR / "aws_billing.csv"
azure_path = RAW_DIR / "azure_billing.csv"

aws_data.to_csv(aws_path, index=False)
azure_data.to_csv(azure_path, index=False)

# --------------------------------
# 7. Display Dataset Information
# --------------------------------

print("\nAWS BILLING DATA")
print(aws_data.head())

print("\nAZURE BILLING DATA")
print(azure_data.head())

print("\nAWS Records:", len(aws_data))
print("Azure Records:", len(azure_data))

print("\nAWS Total Cost:", aws_data["Cost_USD"].sum())
print("Azure Total Cost:", azure_data["Cost_USD"].sum())

print("\nBoth billing CSV files saved successfully!")
