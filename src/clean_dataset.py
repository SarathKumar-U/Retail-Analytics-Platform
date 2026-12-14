from pathlib import Path

import pandas as pd


# ==========================================
# PROJECT: RETAIL ANALYTICS PLATFORM
# TASK: DATA CLEANING AND VALIDATION
# ==========================================

# STEP 1: DEFINE FILE PATHS

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_PATH = BASE_DIR / "data" / "raw" / "Sample - Superstore.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "superstore_cleaned.csv"


# STEP 2: CHECK SOURCE FILE

if not RAW_PATH.exists():
    raise FileNotFoundError(
        f"Original dataset not found: {RAW_PATH}"
    )


# STEP 3: LOAD ORIGINAL DATASET

df = pd.read_csv(
    RAW_PATH,
    encoding="latin1",
    dtype={"Postal Code": "string"}
)

original_rows = len(df)

print("=" * 60)
print("RETAIL ANALYTICS - DATA CLEANING")
print("=" * 60)

print("\n1. ORIGINAL DATASET")
print("Total records:", original_rows)
print("Total columns:", len(df.columns))


# STEP 4: VALIDATE REQUIRED COLUMNS

required_columns = [
    "Row ID",
    "Order ID",
    "Customer ID",
    "Order Date",
    "Ship Date",
    "Postal Code",
    "Sales",
    "Quantity",
    "Discount",
    "Profit"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Required columns missing: {missing_columns}"
    )


# STEP 5: CONVERT DATE COLUMNS

print("\n2. DATE CONVERSION")

for column in ["Order Date", "Ship Date"]:
    df[column] = pd.to_datetime(
        df[column],
        format="%m/%d/%Y",
        errors="raise"
    )

print("Order Date conversion: Successful")
print("Ship Date conversion: Successful")


# STEP 6: CORRECT POSTAL CODES

print("\n3. POSTAL CODE CORRECTION")

# Reject invalid non-numeric postal codes instead of silently changing them.
postal_codes = pd.to_numeric(
    df["Postal Code"],
    errors="coerce"
)

invalid_postal_values = (
    df["Postal Code"].notna() & postal_codes.isna()
)

if invalid_postal_values.any():
    raise ValueError(
        "Non-numeric postal codes detected."
    )

if postal_codes.dropna().mod(1).ne(0).any():
    raise ValueError(
        "Non-integer postal codes detected."
    )

df["Postal Code"] = (
    postal_codes.astype("Int64")
    .astype("string")
    .str.zfill(5)
)

print("Postal Code data type:", df["Postal Code"].dtype)
print("Postal code correction: Successful")


# STEP 7: VALIDATE DATA INTEGRITY

print("\n4. DATA INTEGRITY VALIDATION")

missing_values = int(df.isnull().sum().sum())
duplicate_rows = int(df.duplicated().sum())
duplicate_ids = int(df["Row ID"].duplicated().sum())

invalid_postal_codes = int(
    (~df["Postal Code"].str.fullmatch(r"\d{5}", na=False)).sum()
)

print("Original records:", original_rows)
print("Cleaned records:", len(df))
print("Missing values:", missing_values)
print("Duplicate rows:", duplicate_rows)
print("Duplicate Row IDs:", duplicate_ids)
print("Invalid postal codes:", invalid_postal_codes)


# STEP 8: ENFORCE VALIDATION

if len(df) != original_rows:
    raise ValueError("Record count changed during cleaning.")

if missing_values > 0:
    raise ValueError("Missing values detected.")

if duplicate_rows > 0:
    raise ValueError("Duplicate rows detected.")

if duplicate_ids > 0:
    raise ValueError("Duplicate Row IDs detected.")

if invalid_postal_codes > 0:
    raise ValueError("Invalid postal codes detected.")


# STEP 9: SAVE CLEANED DATASET

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(OUTPUT_PATH, index=False)

print("\n5. CLEANED DATASET SAVED")
print("Location:", OUTPUT_PATH)
print("Final records:", len(df))

print("\n" + "=" * 60)
print("DATA CLEANING AND VALIDATION PASSED!")
print("=" * 60)
