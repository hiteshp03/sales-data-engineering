from google.cloud import bigquery

PROJECT_ID = "sales-data-engineering-518315"

client = bigquery.Client(project=PROJECT_ID)

query = """
SELECT
    product,
    COUNT(*) AS total_orders,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(total_amount), 2) AS total_revenue

FROM
    `sales-data-engineering-518315.sales_dataset.sales`

GROUP BY
    product

ORDER BY
    total_revenue DESC
"""

print("Executing BigQuery SQL query...")

query_job = client.query(query)

results = query_job.result()

print("\nSALES ANALYSIS REPORT")
print("-" * 65)

for row in results:
    print(
        f"Product: {row.product:<12} | "
        f"Orders: {row.total_orders:<6} | "
        f"Revenue: {row.total_revenue}"
    )

print("-" * 65)
print("Query executed successfully!")