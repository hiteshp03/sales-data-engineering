import pandas as pd

FILE_PATH = "data/processed/bigquery_sales_export.csv"

print("Loading sales dataset...")

df = pd.read_csv(FILE_PATH)

print("\nDATA QUALITY REPORT")
print("=" * 45)

# 1. Total records
print("Total records:", len(df))

# 2. Duplicate orders
duplicates = df["order_id"].duplicated().sum()

print("Duplicate orders:", duplicates)

# 3. Missing values
missing_values = df.isnull().sum().sum()

print("Missing values:", missing_values)

# 4. Invalid prices
invalid_prices = (df["price"] <= 0).sum()

print("Invalid prices:", invalid_prices)

# 5. Invalid quantities
invalid_quantities = (df["quantity"] <= 0).sum()

print("Invalid quantities:", invalid_quantities)

# 6. Revenue validation
df["calculated_amount"] = df["quantity"] * df["price"]

incorrect_amounts = (
    (df["calculated_amount"] - df["total_amount"]).abs() > 0.01
).sum()

print("Incorrect total amounts:", incorrect_amounts)

print("=" * 45)

if (
    duplicates == 0
    and missing_values == 0
    and invalid_prices == 0
    and invalid_quantities == 0
    and incorrect_amounts == 0
):
    print("DATA QUALITY STATUS: PASSED")
else:
    print("DATA QUALITY STATUS: FAILED")