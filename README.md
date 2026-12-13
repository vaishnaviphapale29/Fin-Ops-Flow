# FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

## Project Overview

FinOpsFlow is a Cloud Cost Intelligence and Unit Economics project designed to analyze cloud billing data from different cloud providers such as AWS and Microsoft Azure.

The project aims to standardize cloud cost data, analyze spending patterns, identify cost anomalies, and calculate business metrics such as cost per active user.

This project is being developed as part of a Data Analytics internship at Infotact Solutions.

## Project Objectives

- Collect and process cloud billing data.
- Analyze AWS and Azure cloud expenses.
- Standardize billing data into a common format.
- Store and query processed data efficiently.
- Calculate cloud cost and unit economics metrics.
- Identify unusual spending patterns.
- Generate meaningful reports and visualizations.

## Technologies Used

- Python
- Pandas
- NumPy
- PyArrow
- DuckDB
- Matplotlib
- Seaborn
- Git and GitHub

## Project Structure

```text
Fin-Ops-Flow/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── outputs/
├── src/
│   └── generate_mock_data.py
│
├── docs/
├── tests/
├── first.py
└── README.md
```

## Work Completed – Day 2

- Reviewed the assigned FinOpsFlow project requirements.
- Created the project directory structure.
- Initialized the Git repository.
- Created and connected the GitHub repository.
- Configured the Python 3.13 environment.
- Installed the required Python libraries.

## Work Completed – Data Generation

- Created a Python script to generate synthetic AWS billing data.
- Created a Python script to generate synthetic Azure billing data.
- Generated sample billing records using NumPy.
- Converted the generated records into Pandas DataFrames.
- Explored the datasets using `head()`, `info()`, and `describe()`.
- Exported the generated datasets into CSV files.

### Generated Datasets

- `aws_billing.csv`
- `azure_billing.csv`

**Note:** The current datasets contain synthetic sample data generated for development and testing purposes. They are not actual AWS or Azure billing records.

## Upcoming Work

- Data cleaning and validation.
- FOCUS data standardization.
- Parquet file generation using PyArrow.
- Cloud cost analysis using DuckDB.
- Unit economics calculation.
- Cost anomaly detection.
- Dashboard development.
- Final documentation and project presentation.

## Project Status

Currently, the project is in the initial development phase. AWS and Azure mock billing data generation has been completed successfully.

More features and analytical modules will be added progressively.

---

**Developed as part of the Infotact Solutions Data Analytics Internship.**