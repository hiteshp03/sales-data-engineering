from google.cloud import bigquery
import pandas as pd

PROJECT_ID = "sales-data-engineering-518315"

client = bigquery.Client(project=PROJECT_ID)

query = """
SELECT
    order_id,
    customer_name,
    product,
    quantity,
    price,
    order_date,
    city,
    total_amount
FROM
    `sales-data-engineering-518315.sales_dataset.sales`
LIMIT 100
"""

print("Fetching data from BigQuery...")

query_job = client.query(query)

# Retrieve results into Pandas
results = query_job.result()

df = pd.DataFrame([dict(row) for row in results])
df["order_date"] = pd.to_datetime(df["order_date"])
print("\nData retrieved successfully!")

print("\nFirst 5 records:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nTotal records:", len(df))

print("\nUpdated data types:")
print(df.dtypes)