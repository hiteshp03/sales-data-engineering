from google.cloud import bigquery
import pandas as pd
import os

PROJECT_ID = "sales-data-engineering-518315"

client = bigquery.Client(project=PROJECT_ID)

query = """
SELECT *
FROM `sales-data-engineering-518315.sales_dataset.sales`
"""

print("Fetching complete sales data from BigQuery...")

query_job = client.query(query)
results = query_job.result()

df = pd.DataFrame([dict(row) for row in results])

df["order_date"] = pd.to_datetime(df["order_date"])

output_path = "data/processed/bigquery_sales_export.csv"

os.makedirs("data/processed", exist_ok=True)

df.to_csv(output_path, index=False)

print("\nExport completed successfully!")
print("Total records exported:", len(df))
print("File saved at:", output_path)