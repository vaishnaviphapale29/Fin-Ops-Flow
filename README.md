# FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

## Project Overview
FinOpsFlow is a Cloud Cost Intelligence and Unit Economics project designed to analyze cloud billing data, monitor infrastructure spending, and generate meaningful cost insights.

The project aims to standardize cloud billing data from AWS and Azure, analyze cloud expenses, and help organizations understand their cloud spending patterns.

## Objectives
- Analyze AWS and Azure cloud billing data.
- Clean and validate billing datasets.
- Convert CSV billing files into Parquet format.
- Store and analyze data using DuckDB.
- Generate provider-wise, account-wise, service-wise, and daily cost reports.
- Visualize cloud spending trends.
- Identify unusual spending patterns.
- Calculate unit economics using application usage metrics.

## Technologies Used
- Python
- Pandas
- NumPy
- PyArrow
- DuckDB
- Matplotlib
- Seaborn
- SQL
- Git and GitHub

## Project Structure

```text
FinOpsFlow/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── outputs/
│   └── visualizations/
│
├── src/
│   ├── generate_mock_data.py
│   ├── data_cleaning.py
│   ├── convert_to_parquet.py
│   ├── load_duckdb.py
│   └── visualize_cost_analysis.py
│
├── docs/
├── tests/
├── README.md
└── .gitignore
```

## Project Workflow

1. **Data Generation:** Generate synthetic AWS and Azure billing datasets.
2. **Data Cleaning:** Handle missing values, duplicate records, invalid values, and data types.
3. **Data Conversion:** Convert cleaned CSV files into Parquet format using PyArrow.
4. **Database Integration:** Load Parquet data into DuckDB for analytical queries.
5. **Cost Analysis:** Generate daily, provider-wise, account-wise, and service-wise cost reports.
6. **Data Visualization:** Create charts to understand cloud cost trends and comparisons.

## Current Implemented Features
- Synthetic AWS and Azure billing data generation.
- Data cleaning and validation.
- CSV to Parquet conversion.
- DuckDB database integration.
- Cloud cost summary analysis.
- Daily cloud cost analysis.
- Account-wise cost analysis.
- Service-wise cost comparison.
- Data visualization.

## Upcoming Features
- FOCUS 1.0 billing data standardization.
- Unit economics calculations.
- Cost per user and cost per API call.
- Anomaly detection using Isolation Forest.
- Cloud cost dashboard.
- Spending alerts and advanced analytics.

## Dataset Information

This project currently uses **synthetic AWS and Azure billing datasets** created for development and testing purposes.

The datasets include:
- Date
- Account ID
- Service
- Region
- Usage Amount
- Usage Unit
- Cost (USD)

These are simulated records and do not represent actual cloud provider billing information.

## How to Run the Project

### 1. Install Required Libraries

```bash
pip install pandas numpy pyarrow duckdb matplotlib seaborn
```

### 2. Generate Mock Data

```bash
python src/generate_mock_data.py
```

### 3. Clean Billing Data

```bash
python src/data_cleaning.py
```

### 4. Convert CSV to Parquet

```bash
python src/convert_to_parquet.py
```

### 5. Load Data into DuckDB and Generate Reports

```bash
python src/load_duckdb.py
```

### 6. Generate Visualizations

```bash
python src/visualize_cost_analysis.py
```

### FOCUS 1.0 Standardization Engine

The FOCUS Standardization Engine is designed to convert AWS and Azure billing datasets into a common FOCUS-aligned structure.

**Implemented Activities:**
- Loaded cleaned AWS and Azure billing datasets.
- Validated required input columns.
- Standardized provider-specific column names.
- Mapped billing account, provider, service, region, usage quantity, and effective cost fields.
- Combined AWS and Azure billing records into a single dataset.
- Performed standardized data validation.
- Exported standardized data into CSV and Parquet formats.
- Generated a standardization validation report.

**Standardized Fields:**
- BillingAccountId
- BillingCurrency
- BillingPeriodStart
- BillingPeriodEnd
- ChargeCategory
- ChargePeriodStart
- ChargePeriodEnd
- EffectiveCost
- ProviderName
- RegionName
- ServiceName
- UsageQuantity
- UsageUnit

**Output Files:**
- `data/processed/focus_standardized.csv`
- `data/processed/focus_standardized.parquet`
- `outputs/focus_standardization_report.csv`

**Note:** This is a FOCUS-aligned prototype using the available synthetic billing fields. It does not yet implement the complete FOCUS 1.0 schema.


## Day 9 – DAU & API Calls Dataset Generation

### Objective
Generated synthetic application usage datasets to support cloud cost and unit economics analysis.

### Tasks Completed

**1. DAU Dataset Generation**
- Generated Daily Active Users (DAU) data.
- Created daily records for AWS and Azure accounts.
- Included Date, Account_ID, and DAU columns.
- Saved the dataset in CSV format.

**2. API Calls Dataset Generation**
- Generated synthetic daily API request data.
- Used DAU values to estimate API calls.
- Included Date, Account_ID, and API_Calls columns.
- Saved the dataset in CSV format.

### Output Files
- `data/raw/dau_data.csv`
- `data/raw/api_calls_data.csv`

### Technologies Used
- Python
- Pandas
- NumPy
- pathlib

### Outcome
Successfully generated synthetic DAU and API Calls datasets. These datasets will be used in the next stage to integrate application usage metrics with cloud billing data and calculate unit economics.

*Note: The generated datasets contain synthetic mock data and do not represent actual production usage.*

## Project Goal

The main goal of FinOpsFlow is to build a practical cloud financial analytics solution that helps organizations understand infrastructure costs, monitor spending, and make data-driven cost optimization decisions.

## Author
**Vaishnavi Phapale**

B.E. – Artificial Intelligence and Data Science

## Internship
Data Associate L1 Intern – Infotact Solutions