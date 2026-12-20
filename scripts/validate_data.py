
import pandas as pd

FILE = "data/processed/cleaned_sales_data.csv"

df = pd.read_csv(FILE)

print("Starting data validation...\n")

checks = {
    "Order IDs are unique":
        df["order_id"].is_unique,

    "No missing values":
        df.isnull().sum().sum() == 0,

    "Quantity is positive":
        (df["quantity"] > 0).all(),

    "Price is positive":
        (df["price"] > 0).all(),

    "Total amount is correct":
        (
            (df["total_amount"] -
             df["quantity"] * df["price"]).abs() < 0.01
        ).all()
}

for check_name, result in checks.items():
    status = "PASS" if result else "FAIL"
    print(f"{check_name}: {status}")

if not all(checks.values()):
    raise ValueError("Data validation failed!")

print("\nAll data quality checks passed!")