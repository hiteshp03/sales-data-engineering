import pandas as pd
import numpy as np
from faker import Faker
import random
import os

# Initialize Faker and random generators
fake = Faker()
random.seed(42)
np.random.seed(42)

# Sample product information
products = {
    "Laptop": 55000,
    "Mobile": 25000,
    "Keyboard": 1200,
    "Mouse": 700,
    "Monitor": 12000
}

records = []

# Generate 10,000 sales transactions
for i in range(10000):

    product = random.choice(list(products.keys()))

    quantity = random.randint(1, 10)

    # Introduce small price variations
    price = round(
        products[product] * random.uniform(0.9, 1.1),
        2
    )

    record = {
        "order_id": f"ORD{i + 1:05d}",
        "customer_name": fake.name(),
        "product": product,
        "quantity": quantity,
        "price": price,
        "order_date": fake.date_between(
            start_date="-365d",
            end_date="today"
        ),
        "city": fake.city()
    }

    records.append(record)

# Convert records into a DataFrame
df = pd.DataFrame(records)

# Introduce missing values intentionally
df.loc[10:20, "customer_name"] = np.nan
df.loc[30:35, "price"] = np.nan

# Introduce duplicate records intentionally
df = pd.concat(
    [df, df.iloc[0:10]],
    ignore_index=True
)

# Create raw data directory
os.makedirs("data/raw", exist_ok=True)

# Export raw dataset
df.to_csv(
    "data/raw/sales_data.csv",
    index=False
)

print("Raw sales data generated successfully!")
print("Total records:", len(df))
print("\nFirst five records:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())