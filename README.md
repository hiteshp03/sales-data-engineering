# Sales Data Engineering Project

An end-to-end data engineering project that processes sales data using Python, Pandas, and Google Cloud BigQuery.

## Project Overview

This project demonstrates an ETL (Extract, Transform, Load) pipeline that extracts raw sales data, cleans and transforms records, validates data quality, and loads the processed dataset into Google BigQuery.

The project also includes SQL-based sales analysis and Python integration with BigQuery.

## Technologies Used

- Python
- Pandas
- SQL
- Google Cloud Platform (GCP)
- Google BigQuery
- PyArrow
- Git and GitHub

## Project Architecture

```text
Raw Sales Data (CSV)
        |
        v
Python Data Extraction
        |
        v
Pandas Transformation
        |
        v
Data Quality Validation
        |
        v
Processed CSV
        |
        v
Google BigQuery
        |
        v
SQL Analytics
        |
        v
Python Data Retrieval
```

## ETL Pipeline

### 1. Extract
- Read raw sales data from CSV files.
- Extracted 10,010 records.

### 2. Transform
- Removed duplicate orders.
- Handled missing values.
- Converted data types.
- Removed invalid prices and quantities.
- Standardized product and customer names.
- Calculated total sales amounts.

### 3. Validate
Implemented data quality checks for:
- Duplicate orders.
- Missing values.
- Invalid prices.
- Invalid quantities.
- Incorrect total amounts.

### 4. Load
- Connected Python to Google BigQuery.
- Loaded processed sales records into a BigQuery table.
- Successfully loaded 9,983 records.

## Data Quality Results

| Validation | Result |
|---|---:|
| Processed Records | 9,983 |
| Duplicate Orders | 0 |
| Missing Values | 0 |
| Invalid Prices | 0 |
| Invalid Quantities | 0 |
| Incorrect Total Amounts | 0 |
| Validation Status | PASSED |

## BigQuery Analysis

Performed SQL analysis using:

- GROUP BY
- ORDER BY
- COUNT
- SUM
- AVG
- DISTINCT
- RANK
- Window Functions

Analysed product revenue, monthly sales, and city-wise performance.

## Python and BigQuery Integration

Implemented Python scripts to:

- Authenticate with Google Cloud using Application Default Credentials.
- Connect to BigQuery.
- Execute SQL queries from Python.
- Retrieve BigQuery records into Pandas DataFrames.
- Export cloud data into CSV files.

## Project Structure

```text
sales-data-engineering/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── scripts/
│   ├── generate_data.py
│   ├── transform_data.py
│   ├── validate_data.py
│   ├── bigquery_connection.py
│   ├── query_bigquery.py
│   ├── bigquery_to_pandas.py
│   ├── export_bigquery_data.py
│   ├── data_quality_check.py
│   └── etl_pipeline.py
│
├── sql/
├── dags/
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```
## Architecture

![Sales Data Engineering Architecture](images/architecture.png)


## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/hiteshp03/sales-data-engineering.git
```

### 2. Navigate to the project

```bash
cd sales-data-engineering
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the ETL pipeline

Configure Google Cloud authentication and your BigQuery project ID first.

```bash
gcloud auth application-default login
```

Then execute:

```bash
python scripts/etl_pipeline.py
```

## Key Learning Outcomes

- Building an end-to-end ETL pipeline.
- Working with structured sales datasets.
- Data cleaning and transformation using Pandas.
- Writing analytical SQL queries.
- Integrating Python with Google BigQuery.
- Implementing data quality checks.
- Automating data processing workflows.

## Author

Hitesh Patil

GitHub: https://github.com/hiteshp03