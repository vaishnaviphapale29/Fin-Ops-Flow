# FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

## 1. Project Overview

FinOpsFlow is a Cloud Cost Intelligence and Unit Economics project designed to analyze cloud billing data, monitor cloud expenses, calculate cost efficiency, and identify unusual spending patterns.

The project processes AWS and Azure billing data, standardizes billing information using a FOCUS-aligned approach, stores data in DuckDB, and combines cloud costs with application usage metrics such as Daily Active Users (DAU) and API Calls.

It also calculates unit economics, estimates profitability using synthetic revenue data, and detects unusual cloud spending using the Isolation Forest machine learning algorithm.

**Note:** Billing, telemetry, and revenue data used in the current prototype are synthetic.

## 2. Project Objectives

- Process and clean AWS and Azure billing datasets.
- Standardize cloud billing data using a FOCUS-aligned structure.
- Store and analyze cloud billing data using DuckDB.
- Convert CSV data into Parquet format using PyArrow.
- Integrate billing costs with DAU and API Calls.
- Calculate cost per user and cost per API call.
- Build profitability analysis using dbt and SQL.
- Detect unusual cloud spending using Isolation Forest.
- Develop a cloud cost monitoring dashboard.
- Generate alerts for detected cost anomalies.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and automation |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical operations and synthetic data generation |
| PyArrow | CSV and Parquet processing |
| DuckDB | Analytical database |
| SQL | Data transformation and analysis |
| dbt Core | Data transformation pipeline |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Anomaly detection |
| Joblib | Saving the trained ML model |
| Git & GitHub | Version control |

## 4. Project Modules and Progress

### Day 1 – Project Setup
- Understood project requirements and architecture.
- Created the project directory structure.
- Configured Python environment.
- Installed required libraries.
- Initialized Git and GitHub repository.

### Day 2 – Synthetic Billing Data Generation
- Generated AWS and Azure billing datasets.
- Created billing records containing dates, accounts, services, regions, usage, and costs.
- Used Pandas and NumPy for data generation.

### Day 3 – Data Cleaning and Quality Checks
- Handled missing values.
- Checked duplicate records.
- Validated data types and invalid values.
- Generated a data quality report.

### Day 4 – Parquet Conversion
- Processed cleaned billing datasets.
- Converted CSV files into Parquet format using PyArrow.
- Used Snappy compression.
- Verified converted records and columns.

### Day 5 – DuckDB Integration
- Configured DuckDB database.
- Loaded AWS and Azure billing datasets.
- Created combined billing views.
- Performed service-wise and cloud cost analysis.

### Day 6 – Advanced DuckDB Analytics
Generated the following reports:
- Data Validation Report
- Cloud Cost Summary
- Daily Cloud Cost Report
- Account Cost Summary
- Service Cost Comparison

### Day 7 – Cost Analysis Visualization
Created and saved visualizations:
- Provider Cost Comparison
- Daily Cloud Cost Trend
- Service Cost Analysis
- Account Cost Analysis

### Day 8 – FOCUS Standardization
- Created a FOCUS-aligned billing standardization prototype.
- Mapped AWS and Azure billing columns into common fields.
- Generated standardized CSV and Parquet datasets.
- Created a standardization report.

### Day 9 – Application Usage Data Generation
Generated synthetic application telemetry:
- Daily Active Users (DAU)
- API Calls

These datasets are used to understand the relationship between cloud spending and application usage.

### Day 10 – Usage and Cost Integration
- Integrated billing data with DAU and API Calls.
- Loaded telemetry datasets into DuckDB.
- Joined billing and usage data using date and account information.
- Calculated Cost Per User.
- Calculated Cost Per API Call.

Generated:
- `integrated_usage_cost.csv`

### Day 11 – Profitability Analysis and Anomaly Detection

**Profitability Analysis**
- Generated synthetic revenue data.
- Integrated revenue and cloud cost information.
- Calculated profit and profit margin.
- Created account-level and provider-level profitability summaries.
- Implemented dbt models and SQL transformations.

**Anomaly Detection**
- Implemented the Isolation Forest algorithm using Scikit-learn.
- Analyzed cloud cost, DAU, API Calls, and unit cost metrics.
- Classified records as Normal or Anomaly.
- Saved the trained model using Joblib.
- Generated anomaly reports and visualization.

Current anomaly detection result:
- Total Records: 127
- Normal Records: 120
- Anomaly Records: 7
- Anomaly Percentage: 5.51%

These are model-detected unusual records and require further investigation; they do not automatically indicate fraud or incorrect billing.

## 5. Key Calculations

**Cost Per User**

`Cost Per User = Total Cloud Cost / Daily Active Users`

**Cost Per API Call**

`Cost Per API Call = Total Cloud Cost / Total API Calls`

**Profit**

`Profit = Revenue - Cloud Cost`

**Profit Margin**

`Profit Margin (%) = (Profit / Revenue) × 100`

## 6. Important Output Files

### Data
- `data/raw/` – Raw billing and synthetic telemetry datasets.
- `data/processed/` – Cleaned and standardized billing datasets.
- `data/finops.duckdb` – Local analytical database.

### Reports
- `outputs/data_validation_report.csv`
- `outputs/cloud_cost_summary.csv`
- `outputs/daily_cloud_cost.csv`
- `outputs/account_cost_summary.csv`
- `outputs/service_cost_comparison.csv`
- `outputs/focus_standardization_report.csv`
- `outputs/integrated_usage_cost.csv`
- `outputs/account_profitability.csv`
- `outputs/account_profitability_summary.csv`
- `outputs/anomaly_detection_results.csv`
- `outputs/anomaly_summary.csv`

### Visualizations
- `outputs/visualizations/provider_cost_comparison.png`
- `outputs/visualizations/daily_cloud_cost_trend.png`
- `outputs/visualizations/service_cost_analysis.png`
- `outputs/visualizations/account_cost_analysis.png`
- `outputs/visualizations/cloud_cost_anomalies.png`

## 7. Installation and Execution

### Step 1 – Clone the Repository

```bash
git clone https://github.com/vaishnaviphapale29/Fin-Ops-Flow.git
cd Fin-Ops-Flow
```

### Step 2 – Install Dependencies

```bash
python -m pip install pandas numpy pyarrow duckdb matplotlib seaborn scikit-learn joblib dbt-core dbt-duckdb
```

### Step 3 – Run Python Modules

Run the Python scripts from the project root directory in the required order.

### Step 4 – Configure dbt

Configure the DuckDB database path in the dbt profile file.

Run:

```bash
dbt debug --project-dir finops_dbt
dbt seed --project-dir finops_dbt
dbt run --project-dir finops_dbt
dbt test --project-dir finops_dbt
```

## 8. Current Project Status

**Completed**
- Billing data generation and cleaning
- PyArrow Parquet conversion
- DuckDB integration and analytics
- Cost analysis visualizations
- FOCUS-aligned standardization prototype
- DAU and API Calls generation
- Billing and usage integration
- Unit economics calculations
- dbt profitability pipeline
- Isolation Forest anomaly detection
- Webhook alert integration

**Remaining**
- Apache Superset dashboard
- Cloud cost charts and Sankey visualization
- Final end-to-end testing and documentation

# Discord Webhook Alert Integration

## Overview
This module integrates Discord Webhooks with the FinOpsFlow project to send automatic notifications when cloud cost anomalies are detected.

## Features
- Reads anomaly detection results from a CSV file.
- Identifies records classified as anomalies.
- Generates alert messages for detected anomalies.
- Sends notifications to a Discord channel using Webhooks.
- Uses environment variables to protect the webhook URL.

## Technologies Used
- Python
- Pandas
- Requests
- Discord Webhooks

## Input
`outputs/anomaly_detection_results.csv`

## Output
Discord notifications containing detected cloud cost anomaly details.

## How to Run

1. Install the required library:

```bash
pip install requests pandas
```

2. Set the Discord webhook URL as an environment variable:

```powershell
$env:DISCORD_WEBHOOK_URL = "YOUR_DISCORD_WEBHOOK_URL"
```

3. Run the script:

```bash
python src/send_webhook_alerts.py
```

## Result
Successfully integrated Discord Webhook notifications with the anomaly detection module. The system successfully sent 7 anomaly alerts to the Discord channel.

## Note
This project uses synthetic cloud billing and telemetry data. The webhook URL must remain private and should never be committed to GitHub.

## 9. Important Notes and Limitations

- Current billing, telemetry, and revenue datasets are synthetic.
- Profitability results are based on simulated revenue and do not represent actual business profit.
- FOCUS standardization is currently a prototype and is not fully validated against the official FOCUS 1.0 specification.
- Isolation Forest results are intended for exploratory anomaly detection and require further validation before production use.
- The DuckDB database file is maintained locally and should not be uploaded to GitHub.

## 10. Future Enhancements

- Build an Apache Superset financial dashboard.
- Add interactive cloud cost visualizations.
- Implement Sankey charts for cost flow analysis.
- Integrate public cloud billing datasets.
- Improve anomaly detection and monitoring.

## 11. Author

**Vaishnavi Phapale**

B.E. – Artificial Intelligence and Data Science

GitHub: [vaishnaviphapale29](https://github.com/vaishnaviphapale29)

---

**Project: FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine**