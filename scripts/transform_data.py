
import pandas as pd
import os

INPUT_FILE = "data/raw/sales_data.csv"
OUTPUT_FILE = "data/processed/cleaned_sales_data.csv"

# Step 1: Read raw data
df = pd.read_csv(INPUT_FILE)

print("Original record count:", len(df))

# Step 2: Remove duplicate orders
df = df.drop_duplicates(subset=["order_id"])

# Step 3: Remove records with missing critical fields
df = df.dropna(
    subset=["customer_name", "price", "product"]
)

# Step 4: Convert data types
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

# Step 5: Remove invalid records
df = df.dropna(
    subset=["order_date", "quantity", "price"]
)

df = df[
    (df["quantity"] > 0) &
    (df["price"] > 0)
].copy()

# Step 6: Create a calculated column
df["total_amount"] = (
    df["quantity"] * df["price"]
).round(2)

# Step 7: Standardize text fields
df["customer_name"] = (
    df["customer_name"].str.strip()
)

df["product"] = (
    df["product"].str.strip().str.title()
)

# Step 8: Save processed data
os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    OUTPUT_FILE,
    index=False
)

# Step 9: Display summary
print("\nData cleaning completed!")

print("Cleaned record count:", len(df))

print(
    "Remaining duplicates:",
    df.duplicated(subset=["order_id"]).sum()
)

print(
    "Remaining missing values:",
    df.isnull().sum().sum()
)

print(
    "Total sales amount:",
    round(df["total_amount"].sum(), 2)
)

print("\nProcessed data preview:")
print(df.head())
