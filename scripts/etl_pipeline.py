import pandas as pd
from google.cloud import bigquery
import os
import logging

# --------------------------------
# CONFIGURATION
# --------------------------------

PROJECT_ID = "sales-data-engineering-518315"

INPUT_FILE = "data/raw/sales_data.csv"

OUTPUT_FILE = "data/processed/cleaned_sales_data.csv"

TABLE_ID = (
    "sales-data-engineering-518315."
    "sales_dataset.sales_etl_test"
)

# Logging configuration

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/etl_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# --------------------------------
# STEP 1: EXTRACT
# --------------------------------

def extract_data():

    logging.info("Starting data extraction")

    print("\nSTEP 1: EXTRACTING DATA")

    df = pd.read_csv(INPUT_FILE)

    print("Records extracted:", len(df))

    logging.info(
        f"Records extracted: {len(df)}"
    )

    return df


# --------------------------------
# STEP 2: TRANSFORM
# --------------------------------

def transform_data(df):

    print("\nSTEP 2: TRANSFORMING DATA")

    original_count = len(df)

    # Remove duplicates

    df = df.drop_duplicates(
        subset=["order_id"]
    )

    # Remove missing critical values

    df = df.dropna(
        subset=[
            "customer_name",
            "price",
            "product"
        ]
    )

    # Convert data types

    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

    df["quantity"] = pd.to_numeric(
        df["quantity"],
        errors="coerce"
    )

    df["price"] = pd.to_numeric(
        df["price"],
        errors="coerce"
    )

    # Remove invalid records

    df = df.dropna(
        subset=[
            "order_date",
            "quantity",
            "price"
        ]
    )

    df = df[
        (df["quantity"] > 0) &
        (df["price"] > 0)
    ].copy()

    # Calculate total amount

    df["total_amount"] = (
        df["quantity"] * df["price"]
    ).round(2)

    # Standardize text

    df["customer_name"] = (
        df["customer_name"].str.strip()
    )

    df["product"] = (
        df["product"].str.strip().str.title()
    )

    print("Original records:", original_count)

    print("Processed records:", len(df))

    logging.info(
        f"Transformation completed: {len(df)} records"
    )

    return df


# --------------------------------
# STEP 3: VALIDATE
# --------------------------------

def validate_data(df):

    print("\nSTEP 3: VALIDATING DATA")

    duplicates = df["order_id"].duplicated().sum()

    missing = df.isnull().sum().sum()

    invalid_prices = (
        df["price"] <= 0
    ).sum()

    invalid_quantities = (
        df["quantity"] <= 0
    ).sum()

    calculated_amount = (
        df["quantity"] * df["price"]
    ).round(2)

    incorrect_amounts = (
        (calculated_amount - df["total_amount"]).abs() > 0.01
    ).sum()

    print("Duplicates:", duplicates)

    print("Missing values:", missing)

    print("Invalid prices:", invalid_prices)

    print("Invalid quantities:", invalid_quantities)

    print("Incorrect amounts:", incorrect_amounts)

    if any([
        duplicates,
        missing,
        invalid_prices,
        invalid_quantities,
        incorrect_amounts
    ]):
        logging.error("Data validation failed")

        raise ValueError(
            "Data quality validation failed"
        )

    print("DATA QUALITY: PASSED")

    logging.info("Data validation passed")


# --------------------------------
# STEP 4: SAVE PROCESSED DATA
# --------------------------------

def save_data(df):

    print("\nSTEP 4: SAVING PROCESSED DATA")

    os.makedirs(
        "data/processed",
        exist_ok=True
    )

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("Saved:", OUTPUT_FILE)

    logging.info("Processed CSV saved successfully")


# --------------------------------
# STEP 5: LOAD INTO BIGQUERY
# --------------------------------

def load_to_bigquery(df):

    print("\nSTEP 5: LOADING INTO BIGQUERY")

    client = bigquery.Client(
        project=PROJECT_ID
    )

    job_config = bigquery.LoadJobConfig(
        write_disposition="WRITE_TRUNCATE"
    )

    job = client.load_table_from_dataframe(
        df,
        TABLE_ID,
        job_config=job_config
    )

    job.result()

    print("BigQuery loading completed!")

    print("Records loaded:", job.output_rows)

    logging.info(
        f"BigQuery loading completed: {job.output_rows} records"
    )


# --------------------------------
# MAIN ETL PIPELINE
# --------------------------------

def main():

    try:

        print("=" * 50)

        print("SALES DATA ENGINEERING ETL PIPELINE")

        print("=" * 50)

        # Extract

        df = extract_data()

        # Transform

        df = transform_data(df)

        # Validate

        validate_data(df)

        # Save

        save_data(df)

        # Load

        load_to_bigquery(df)

        print("\n" + "=" * 50)

        print("ETL PIPELINE COMPLETED SUCCESSFULLY")

        print("=" * 50)

        logging.info("ETL pipeline completed successfully")

    except Exception as e:

        print("\nETL PIPELINE FAILED:", str(e))

        logging.exception("ETL pipeline failed")

        raise


if __name__ == "__main__":

    main()