from google.cloud import bigquery

PROJECT_ID = "sales-data-engineering-518315"

try:
    client = bigquery.Client(project=PROJECT_ID)

    print("Successfully connected to BigQuery!")

    print("Project ID:", client.project)

    datasets = list(client.list_datasets())

    print("\nAvailable datasets:")

    for dataset in datasets:
        print(dataset.dataset_id)

except Exception as e:
    print("Connection failed:", e)