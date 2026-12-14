from pathlib import Path

import pandas as pd


# ==========================================
# PROJECT: RETAIL ANALYTICS PLATFORM
# TASK: DATA QUALITY VALIDATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
FILE_PATH = BASE_DIR / "data" / "processed" / "superstore_cleaned.csv"


# STEP 1: CHECK FILE

if not FILE_PATH.exists():
    raise FileNotFoundError(
        f"Cleaned dataset not found: {FILE_PATH}. "
        "Run clean_dataset.py first."
    )


# STEP 2: LOAD DATASET

df = pd.read_csv(
    FILE_PATH,
    dtype={"Postal Code": str}
)

print("=" * 60)
print("RETAIL ANALYTICS - DATA QUALITY VALIDATION")
print("=" * 60)

issues = []


# STEP 3: CHECK REQUIRED COLUMNS

required_columns = [
    "Row ID", "Order ID", "Customer ID",
    "Product ID", "Product Name", "Category",
    "Sub-Category", "Region", "Country",
    "Postal Code", "Sales", "Quantity",
    "Discount", "Profit"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

print("\n1. REQUIRED COLUMN VALIDATION")
print("Missing columns:", missing_columns)

if missing_columns:
    issues.append("Required columns are missing.")


# Continue detailed checks only when required columns exist.
if not missing_columns:

    # STEP 4: MISSING VALUES

    missing_values = int(df.isnull().sum().sum())

    print("\n2. MISSING VALUE CHECK")
    print("Total missing values:", missing_values)

    if missing_values > 0:
        issues.append("Missing values detected.")

    # STEP 5: DUPLICATE CHECKS

    duplicate_rows = int(df.duplicated().sum())
    duplicate_ids = int(df["Row ID"].duplicated().sum())

    print("\n3. DUPLICATE CHECK")
    print("Duplicate rows:", duplicate_rows)
    print("Duplicate Row IDs:", duplicate_ids)

    if duplicate_rows > 0:
        issues.append("Duplicate rows detected.")

    if duplicate_ids > 0:
        issues.append("Duplicate Row IDs detected.")

    # STEP 6: CATEGORY AND REGION VALIDATION

    valid_categories = {
        "Furniture", "Office Supplies", "Technology"
    }

    valid_regions = {
        "East", "West", "Central", "South"
    }

    invalid_categories = int(
        (~df["Category"].isin(valid_categories)).sum()
    )

    invalid_regions = int(
        (~df["Region"].isin(valid_regions)).sum()
    )

    print("\n4. CATEGORY AND REGION VALIDATION")
    print("Invalid categories:", invalid_categories)
    print("Invalid regions:", invalid_regions)

    if invalid_categories > 0:
        issues.append("Invalid category values detected.")

    if invalid_regions > 0:
        issues.append("Invalid region values detected.")

    # STEP 7: NUMERICAL VALIDATION

    numeric_columns = [
        "Sales", "Quantity", "Discount", "Profit"
    ]

    invalid_numeric = {}

    for column in numeric_columns:
        converted = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        invalid_numeric[column] = int(converted.isna().sum())

    negative_sales = int((df["Sales"] < 0).sum())
    invalid_quantity = int((df["Quantity"] <= 0).sum())
    invalid_discount = int(
        ((df["Discount"] < 0) | (df["Discount"] > 1)).sum()
    )

    print("\n5. NUMERICAL VALIDATION")
    print("Invalid numeric values:", invalid_numeric)
    print("Negative sales records:", negative_sales)
    print("Non-positive quantity records:", invalid_quantity)
    print("Invalid discount records:", invalid_discount)

    if any(invalid_numeric.values()):
        issues.append("Invalid numerical values detected.")

    if negative_sales > 0:
        issues.append("Negative sales values detected.")

    if invalid_quantity > 0:
        issues.append("Invalid quantity values detected.")

    if invalid_discount > 0:
        issues.append("Discount values outside the 0-1 range detected.")

    # STEP 8: POSTAL CODE VALIDATION

    invalid_postal_codes = int(
        (~df["Postal Code"].str.fullmatch(r"\d{5}", na=False)).sum()
    )

    print("\n6. POSTAL CODE VALIDATION")
    print("Invalid postal codes:", invalid_postal_codes)

    if invalid_postal_codes > 0:
        issues.append("Invalid postal codes detected.")

    # STEP 9: DATASET SUMMARY

    print("\n7. DATASET SUMMARY")
    print("Total records:", len(df))
    print("Total columns:", len(df.columns))
    print("Categories:", sorted(df["Category"].unique()))
    print("Regions:", sorted(df["Region"].unique()))


# STEP 10: FINAL VALIDATION RESULT

print("\n" + "=" * 60)

if issues:
    print("DATA QUALITY VALIDATION FAILED!")

    for issue in issues:
        print("-", issue)

    raise ValueError(
        f"Data quality validation failed with {len(issues)} issue(s)."
    )

print("DATA QUALITY VALIDATION PASSED!")
print("=" * 60)
