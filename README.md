# FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

## Project Overview

FinOpsFlow is a Cloud Cost Intelligence and Unit Economics project designed to analyze cloud billing data from AWS and Microsoft Azure.

The project focuses on processing, cleaning, standardizing, and analyzing cloud billing data to generate meaningful financial insights and improve cloud cost visibility.

Developed as part of the Data Analytics Internship at Infotact Solutions.

## Project Objectives

- Collect and process cloud billing data.
- Analyze AWS and Azure cloud expenses.
- Standardize billing data into a common format.
- Identify data quality issues.
- Calculate cloud cost and unit economics metrics.
- Detect unusual cloud spending patterns.
- Generate analytical reports and visualizations.

## Technologies Used

- Python 3.13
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
│   │   ├── aws_billing.csv
│   │   └── azure_billing.csv
│   │
│   └── processed/
│       ├── cleaned_aws_billing.csv
│       └── cleaned_azure_billing.csv
│
├── outputs/
│   └── data_quality_report.csv
│
├── src/
│   ├── generate_mock_data.py
│   └── data_cleaning.py
│
├── docs/
├── tests/
├── first.py
└── README.md
```

## Work Completed

### Day 1 – Project Initialization

- Reviewed the assigned FinOpsFlow project requirements.
- Created the project directory structure.
- Initialized Git and created a GitHub repository.
- Configured the Python development environment.
- Connected the GitHub repository.

### Day 2 – Environment Setup and Data Generation

- Installed required Python libraries.
- Generated synthetic AWS billing data using NumPy and Pandas.
- Generated synthetic Azure billing data.
- Created Pandas DataFrames.
- Explored datasets using basic Pandas functions.
- Exported billing datasets into CSV files.

### Day 3 – Data Cleaning and Validation

- Developed a Python data cleaning module.
- Checked missing values and duplicate records.
- Validated date and numeric data types.
- Removed records with missing essential information.
- Identified and removed invalid negative usage and cost records.
- Generated cleaned AWS and Azure billing datasets.
- Created an automated Data Quality Report.

## Generated Datasets

- `aws_billing.csv`
- `azure_billing.csv`
- `cleaned_aws_billing.csv`
- `cleaned_azure_billing.csv`
- `data_quality_report.csv`

**Note:** The current AWS and Azure billing datasets are synthetic sample datasets generated for development and testing. They do not represent actual cloud provider invoices.

## Upcoming Work

- CSV to Parquet conversion using PyArrow.
- DuckDB database setup.
- FOCUS data standardization.
- Cloud cost analysis.
- Cost per active user calculation.
- Anomaly detection.
- Interactive dashboard development.
- Final documentation and presentation.

## Current Project Status

AWS and Azure mock billing data generation, data cleaning, and validation modules have been developed successfully. The project is progressing toward cloud cost standardization and analytics.

### CSV to Parquet Conversion Module

I developed a CSV to Parquet conversion module using Python, Pandas, and PyArrow.

First, I loaded the cleaned AWS and Azure billing CSV files. Then, I converted the data into Parquet format using Pandas and the PyArrow engine.

I used Snappy compression to reduce storage size. After conversion, I read the Parquet files again to verify the record count and column names.

Finally, I generated a conversion summary for both cloud providers.

This module prepares the cleaned billing data for efficient storage and further analysis using DuckDB.
---

**Developed as part of the Infotact Solutions Data Analytics Internship.**