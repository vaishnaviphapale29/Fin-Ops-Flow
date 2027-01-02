# FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

**Individual Project | Infotact Solutions – Data Analytics Internship**

## 1. Project Overview

FinOpsFlow is a cloud cost analytics project designed to analyze cloud billing data, monitor spending patterns, identify unusual costs, and generate useful cost insights.

The project uses mock AWS and Azure billing data for the initial pipeline and an anonymized 100,000-record FOCUS sample dataset for real-data analysis.

It combines Python, SQL, DuckDB, Apache Arrow, dbt, Apache Superset, and Machine Learning techniques.

## 2. Project Objectives

- Analyze cloud billing data from multiple providers.
- Clean and standardize billing records.
- Convert CSV data into Parquet format.
- Store and analyze data using DuckDB.
- Calculate cloud cost and unit economics metrics.
- Build data transformation models using dbt.
- Detect unusual cloud spending patterns.
- Generate automated anomaly alerts.
- Create interactive cloud cost dashboards.
- Identify services and billing categories that need cost investigation.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and backend development |
| Pandas | Data cleaning and analysis |
| PyArrow | Parquet conversion and columnar data processing |
| DuckDB | Analytical database |
| SQL | Data transformation and analysis |
| dbt | Data modelling and testing |
| Scikit-learn | Isolation Forest anomaly detection |
| Apache Superset | Interactive analytics dashboard |
| Streamlit | Planned application frontend |
| Plotly | Planned interactive visualizations |
| Discord Webhook | Anomaly alert notifications |
| Git & GitHub | Version control and project management |

## 4. Project Workflow

### Phase 1 – Mock Billing Data Pipeline

- Generated mock AWS and Azure billing datasets.
- Cleaned billing records and handled data quality issues.
- Converted CSV files into Parquet using PyArrow.
- Stored billing data in DuckDB.
- Created provider-wise, service-wise, account-wise, and daily cost analysis.
- Generated data quality reports and visualizations.

### Phase 2 – FOCUS-Aligned Data Standardization

- Developed a FOCUS-aligned prototype for standardizing billing information.
- Generated standardized CSV and Parquet outputs.
- Created a standardization report.

*Note: This is a FOCUS-aligned prototype, not a claim of complete official FOCUS 1.0 compliance.*

### Phase 3 – Usage and Unit Economics Analysis

- Generated synthetic Daily Active User (DAU) data.
- Generated synthetic API usage data.
- Integrated billing and usage information.
- Calculated cost per user and cost per API call.
- Created integrated analytics outputs.

### Phase 4 – dbt Data Modelling

Implemented dbt models for:

- Billing staging
- Daily cloud cost
- Unit economics
- Profitability staging
- Account profitability
- Profitability summary

**Validation:** 1 seed, 6 models and 27 data tests passed successfully in the mock-data workflow.

### Phase 5 – Profitability Analysis

- Generated synthetic revenue data.
- Integrated revenue and cloud cost information.
- Calculated simulated account profitability.

*Note: Revenue and profit values are generated from mock data and are not actual business financial results.*

### Phase 6 – Machine Learning Anomaly Detection

Implemented an Isolation Forest model using mock billing and usage metrics.

- Detected unusual cost patterns.
- Generated anomaly result files and summary reports.
- Saved the trained model.
- Created anomaly visualizations.

### Phase 7 – Automated Alerts

- Integrated Discord Webhooks.
- Generated alerts for detected mock-data anomalies.
- Used an environment variable to manage the webhook URL securely.

### Phase 8 – Apache Superset Dashboard

Created a cloud cost analytics dashboard containing:

- Cloud provider cost comparison
- Daily cloud cost trend
- Service-wise cost analysis
- Account-wise cost analysis
- Cost per user
- Cost per API call
- Provider cost distribution
- Total cloud cost
- Cost versus API calls
- Cloud cost flow analysis
- Anomaly analysis

Exported a dashboard PDF report.

### Phase 9 – Real FOCUS Sample Dataset Analysis

Used an anonymized FOCUS sample dataset containing 100,000 billing records and 44 columns.

**Dataset audit findings:**

- Total records: 100,000
- Cloud providers: AWS, Microsoft, Oracle and Google Cloud
- Unique services: 97
- Exact duplicate records: 0

Developed Python scripts for:

- Dataset quality auditing
- Provider-wise cost analysis
- Provider and service analysis
- Charge category analysis
- Billing date coverage analysis

Loaded the complete dataset into a separate DuckDB table named `real_focus_billing`, keeping the existing mock-data tables separate.

### Phase 10 – Real Data Backend Development

Developed separate Python backend services.

**Real Data Service**
- Loads the FOCUS dataset into DuckDB.
- Generates overall dataset metrics.
- Provides provider-wise summaries.
- Provides service-wise summaries.
- Reports provider billing date ranges.

**Cost Analysis Service**
- Supports provider filters.
- Supports date range filters.
- Supports charge category filters.
- Calculates billed and effective costs.
- Generates daily cost trends.
- Performs provider and service cost analysis.

**Insights Service**
- Detects unusual daily costs using the IQR method.
- Summarizes high and low anomalies.
- Identifies high-cost services.
- Analyzes billing credits.
- Generates cost investigation insights.

**Real-data anomaly results:** 7 daily anomalies were identified using the IQR method: 5 high anomalies and 2 low anomalies.

These are statistical investigation signals, not confirmed billing errors.

## 5. Key Results

| Metric | Result |
|---|---:|
| Real billing records | 100,000 |
| Cloud providers | 4 |
| Unique services | 97 |
| Real-data daily anomalies | 7 |
| High anomalies | 5 |
| Low anomalies | 2 |
| Mock-data integrated records | 127 |
| Mock-data dbt tests passed | 27 |

The real dataset contains different billing periods for different providers. Provider comparisons should therefore consider comparable date ranges.

## 6. Project Structure

```text
FinOpsFlow/
│
├── app/
│   └── pages/
│
├── backend/
│   ├── services/
│   │   ├── real_data_service.py
│   │   ├── cost_analysis_service.py
│   │   └── insights_service.py
│   ├── test_real_data_service.py
│   ├── test_cost_analysis.py
│   ├── test_insights_service.py
│   └── inspect_database.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── audit_real_dataset.py
│   ├── analyze_real_dataset.py
│   ├── focus_standardization.py
│   ├── integrate_usage_cost.py
│   ├── detect_cost_anomalies.py
│   ├── generate_dau_data.py
│   ├── generate_api_calls_data.py
│   ├── generate_revenue_data.py
│   ├── generate_profitability.py
│   └── send_webhook_alerts.py
│
├── finops_dbt/
│   ├── models/
│   ├── seeds/
│   └── dbt_project.yml
│
├── outputs/
│   ├── real_data_audit/
│   └── visualizations/
│
├── reports/
│   └── FinOpsFlow_Dashboard.pdf
│
├── assets/
├── requirements.txt
├── .gitignore
└── README.md
```

## 7. Important Outputs

- Data quality reports
- Provider cost analysis
- Service cost analysis
- Daily cloud cost analysis
- Integrated usage and cost data
- Account profitability analysis (mock data)
- Anomaly detection results
- Anomaly summary
- Cost anomaly visualization
- FOCUS standardization report
- Superset dashboard PDF

## 8. Data and Project Limitations

- Mock data is used for the initial pipeline and profitability demonstration.
- The FOCUS dataset is an anonymized sample, not live customer billing.
- Google Cloud has only two records in the sample, so conclusions for this provider are limited.
- Provider billing date ranges are different.
- Negative costs may represent credits or adjustments and should not be automatically removed.
- IQR anomalies require further investigation and do not automatically indicate billing errors.
- The current optimization insights are investigation suggestions, not guaranteed cost savings.
- Discord alert deduplication is not yet implemented.

## 9. Future Scope

- Complete the Streamlit application frontend.
- Integrate backend services with interactive dashboard pages.
- Add interactive charts and filters.
- Improve billing category normalization.
- Add comparable-period provider analysis.
- Improve anomaly investigation and optimization recommendations.
- Add downloadable analytical reports.
- Improve application testing and documentation.

## 10. Conclusion

FinOpsFlow combines cloud billing data processing, analytical database management, SQL-based transformations, unit economics, anomaly detection, automated alerts, and dashboard reporting.

The project demonstrates an end-to-end approach to cloud cost intelligence using both mock billing data and an anonymized real-world billing sample.

**Developed as an individual Data Analytics Internship project at Infotact Solutions.**