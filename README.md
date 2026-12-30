# FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

## Project Overview

FinOpsFlow is a cloud cost intelligence and analytics project designed to monitor, analyze, and optimize cloud spending across AWS and Microsoft Azure.

The project combines cloud billing data, usage metrics, data engineering, SQL analytics, machine learning, and interactive dashboards to provide useful insights into cloud costs and resource utilization.

It helps analyze cloud spending, understand unit economics, compare cloud providers, and identify unusual cost patterns using anomaly detection.

**Note:** This project currently uses synthetic (mock) data for development and testing. Real cloud billing data can be integrated in future enhancements.

## Objectives

- Analyze cloud billing data from AWS and Azure.
- Clean and standardize cloud cost records.
- Convert CSV datasets into optimized Parquet files.
- Store and analyze data using DuckDB.
- Build analytical models using dbt and SQL.
- Calculate cost per user and cost per API call.
- Analyze account-level profitability using simulated revenue.
- Detect unusual cloud spending using Machine Learning.
- Send anomaly alerts through Discord Webhooks.
- Create interactive dashboards using Apache Superset.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and automation |
| Pandas | Data cleaning and analysis |
| PyArrow | Parquet conversion and data processing |
| DuckDB | Analytical database |
| SQL | Data querying and analysis |
| dbt Core | Data transformation and testing |
| Apache Superset | Interactive dashboards |
| Scikit-learn | Isolation Forest anomaly detection |
| Matplotlib / Seaborn | Data visualization |
| Docker | Superset environment |
| Discord Webhooks | Anomaly notifications |
| Git & GitHub | Version control |

## Project Architecture

The project follows a data engineering and analytics workflow.

1. **Data Generation:** Synthetic AWS and Azure billing data, DAU data, API calls, and revenue data are generated.
2. **Data Cleaning:** Missing values, duplicate records, and data quality issues are handled.
3. **Data Standardization:** Billing information is transformed into a FOCUS-aligned prototype structure.
4. **Data Conversion:** Cleaned CSV files are converted into Parquet format using PyArrow.
5. **Data Storage:** Processed datasets are loaded into DuckDB.
6. **Data Integration:** Billing data is combined with usage metrics.
7. **Data Transformation:** dbt models transform data and calculate analytical metrics.
8. **Profitability Analysis:** Simulated revenue and cloud costs are used to calculate account-level profitability.
9. **Anomaly Detection:** Isolation Forest identifies unusual cost patterns.
10. **Alert System:** Discord Webhooks send notifications for detected anomalies.
11. **Visualization:** Apache Superset presents cloud cost insights through interactive dashboards.

## Key Features

### 1. Cloud Billing Data Processing
- Synthetic AWS and Azure billing datasets.
- Data cleaning and validation.
- Duplicate and missing-value handling.
- CSV to Parquet conversion using PyArrow.

### 2. Cloud Cost Analytics
- Cloud provider cost comparison.
- Daily cloud cost analysis.
- Service-wise cost analysis.
- Account-wise cost analysis.
- Cloud spending visualizations.

### 3. FOCUS-Aligned Data Standardization

Billing records are transformed into a common structure inspired by the FinOps Open Cost and Usage Specification (FOCUS).

This implementation is a FOCUS-aligned prototype and is not claimed to be fully FOCUS 1.0 compliant.

### 4. Usage and Unit Economics

Billing information is integrated with synthetic usage metrics, including:
- Daily Active Users (DAU)
- API Calls
- Total Cloud Cost
- Cost Per User
- Cost Per API Call

### 5. Data Transformation with dbt

dbt Core and DuckDB are used to create analytical models.

Implemented models include:
- stg_billing
- daily_cloud_cost
- unit_economics
- stg_profitability
- account_profitability
- profitability_summary

The project includes dbt data quality tests to validate transformed data.

### 6. Profitability Analysis

Synthetic revenue data is combined with cloud costs to calculate:
- Total Revenue
- Total Cloud Cost
- Account-level Profit
- Profitability Summary

Revenue and profit values are simulated for demonstration purposes and do not represent actual business financial performance.

### 7. Machine Learning – Anomaly Detection

Isolation Forest is implemented to identify unusual cloud spending patterns.

**Model Configuration:**
- Algorithm: Isolation Forest
- Number of Estimators: 200
- Contamination: 0.05
- Random State: 42

**Features Used:**
- Total Cost
- Daily Active Users
- API Calls
- Cost Per User
- Cost Per API Call

The model identifies unusual records that may require further investigation.

### 8. Automated Alerts

Discord Webhooks are integrated to send notifications when anomalies are detected.

The webhook URL is configured through an environment variable to avoid exposing sensitive information in the source code.

### 9. Interactive Dashboard

Apache Superset is used to build the FinOpsFlow Cloud Cost Intelligence Dashboard.

The dashboard includes:
- Total Cloud Cost
- Average Cost Per User
- Cost Per API Call
- AWS vs Azure Cost Comparison
- Daily Cloud Cost Trend
- Service-wise Cost Analysis
- Account-wise Cost Analysis
- Cloud Provider Cost Distribution
- Cost vs API Calls Analysis
- Cloud Cost Anomaly Detection
- Cloud Cost Flow Analysis (Sankey)

The dashboard is currently built using synthetic data.

## Project Results

The current synthetic-data implementation produced the following results:

| Metric | Result |
|---|---:|
| Integrated Records | 127 |
| Unique Accounts | 6 |
| Total Cloud Cost | $52,066.43 |
| Simulated Revenue | $181,388.85 |
| Simulated Profit | $129,322.42 |
| Analyzed Records | 127 |
| Normal Records | 120 |
| Detected Anomalies | 7 |

These values are generated from mock datasets and are intended for project demonstration and testing.

## Project Structure

```text
Fin-Ops-Flow/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── generate_mock_data.py
│   ├── data_cleaning.py
│   ├── convert_to_parquet.py
│   ├── load_duckdb.py
│   ├── focus_standardization.py
│   ├── generate_dau_data.py
│   ├── generate_api_calls_data.py
│   ├── integrate_usage_cost.py
│   ├── generate_revenue_data.py
│   ├── generate_profitability.py
│   ├── detect_cost_anomalies.py
│   ├── send_webhook_alerts.py
│   └── add_anomaly_table.py
│
├── finops_dbt/
│   ├── models/
│   ├── seeds/
│   └── dbt_project.yml
│
├── outputs/
│   ├── visualizations/
│   ├── anomaly_detection_results.csv
│   ├── anomaly_summary.csv
│   ├── account_profitability.csv
│   └── account_profitability_summary.csv
│
├── reports/
│   └── FinOpsFlow_Dashboard.pdf
│
├── superset-dashboard/
│   └── Apache Superset setup
│
├── README.md
└── .gitignore
```

*Note: This is a representative project structure. Generated files, local database files, and configuration files may vary.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/vaishnaviphapale29/Fin-Ops-Flow.git
cd Fin-Ops-Flow
```

### 2. Install Python Dependencies

```bash
pip install pandas pyarrow duckdb matplotlib seaborn scikit-learn requests dbt-core dbt-duckdb
```

### 3. Run the Data Pipeline

Run the Python scripts from the project root in the required order:

1. Generate mock billing data.
2. Clean the billing datasets.
3. Convert CSV files into Parquet.
4. Load data into DuckDB.
5. Standardize billing records.
6. Generate usage metrics.
7. Integrate usage and billing data.
8. Generate simulated revenue and profitability.
9. Run anomaly detection.
10. Configure and run Discord alerts.

### 4. Run dbt Models

```bash
cd finops_dbt
dbt debug
dbt seed
dbt run
dbt test
```

### 5. Run Apache Superset

Docker Desktop must be installed and running.

Start the Superset environment using the provided Docker Compose configuration from the Superset setup directory.

Open the dashboard interface:

http://localhost:8088

## Anomaly Detection Outputs

The anomaly detection process generates:

- `outputs/anomaly_detection_results.csv`
- `outputs/anomaly_summary.csv`
- `outputs/visualizations/cloud_cost_anomalies.png`
- `outputs/isolation_forest_model.pkl`

The anomaly score is not a probability. Detected anomalies should be investigated before taking action.

## Future Enhancements

- Integrate real AWS and Azure billing datasets.
- Implement automated billing data ingestion.
- Improve FOCUS compliance.
- Add advanced cloud cost optimization recommendations.
- Introduce interactive dashboard filters.
- Improve anomaly detection with real production data.
- Add alert deduplication and monitoring.
- Deploy the analytics dashboard in a production environment.

## Conclusion

FinOpsFlow demonstrates an end-to-end cloud cost analytics workflow by combining data engineering, analytical transformations, machine learning, alert automation, and dashboard visualization.

The project provides a foundation for understanding cloud spending, monitoring usage, analyzing unit economics, and identifying unusual cost patterns.

The current implementation uses synthetic data and can be extended to support real-world cloud billing datasets.

---

**Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

**GitHub:** https://github.com/vaishnaviphapale29/Fin-Ops-Flow