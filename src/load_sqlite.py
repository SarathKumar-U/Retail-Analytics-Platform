
import pandas as pd
import sqlite3
from pathlib import Path

# STEP 1: Define file paths
csv_path = Path("data/processed/superstore_cleaned.csv")
db_path = Path("data/database/retail.db")

# STEP 2: Check cleaned dataset
if not csv_path.exists():
    raise FileNotFoundError(
        f"Cleaned dataset not found: {csv_path}"
    )

# STEP 3: Load cleaned dataset
df = pd.read_csv(
    csv_path,
    dtype={"Postal Code": str}
)

print("=" * 55)
print("RETAIL ANALYTICS - SQLITE DATABASE LOADING")
print("=" * 55)

print("\n1. SOURCE DATA")
print("Records:", len(df))
print("Columns:", len(df.columns))

# STEP 4: Create database directory
db_path.parent.mkdir(parents=True, exist_ok=True)

# STEP 5: Connect to SQLite and load data
try:
    with sqlite3.connect(db_path) as conn:

        df.to_sql(
            "orders",
            conn,
            if_exists="replace",
            index=False
        )

        print("\n2. DATABASE LOADING COMPLETED")

        # STEP 6: Verify database records
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM orders")
        total_records = cursor.fetchone()[0]

        cursor.execute(
            'SELECT COUNT(DISTINCT "Order ID") FROM orders'
        )
        unique_orders = cursor.fetchone()[0]

        cursor.execute(
            'SELECT COUNT(DISTINCT "Customer ID") FROM orders'
        )
        unique_customers = cursor.fetchone()[0]

        cursor.execute(
            'SELECT COUNT(*) FROM orders WHERE "Postal Code" IS NULL'
        )
        missing_postal_codes = cursor.fetchone()[0]

        # STEP 7: Verify postal code storage type
        cursor.execute("PRAGMA table_info(orders)")
        columns = cursor.fetchall()

        postal_column = next(
            col for col in columns if col[1] == "Postal Code"
        )

        postal_data_type = postal_column[2]

        # STEP 8: Display verification results
        print("\n3. DATABASE VALIDATION")
        print("Total records:", total_records)
        print("Unique orders:", unique_orders)
        print("Unique customers:", unique_customers)
        print("Missing postal codes:", missing_postal_codes)
        print("Postal code SQL data type:", postal_data_type)

        # STEP 9: Enforce validation
        if total_records != len(df):
            raise ValueError("Record count mismatch!")

        if unique_orders != df["Order ID"].nunique():
            raise ValueError("Unique order count mismatch!")

        if unique_customers != df["Customer ID"].nunique():
            raise ValueError("Unique customer count mismatch!")

        if missing_postal_codes != 0:
            raise ValueError("Missing postal codes detected!")

        if postal_data_type.upper() != "TEXT":
            raise ValueError("Postal Code was not stored as TEXT!")

        print("\nDATABASE VALIDATION PASSED!")

except sqlite3.Error as error:
    raise RuntimeError(
        f"SQLite database operation failed: {error}"
    ) from error

print("\nSQL DATABASE CREATED SUCCESSFULLY!")
print("Database location:", db_path)
