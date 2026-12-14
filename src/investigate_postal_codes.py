
import pandas as pd

# STEP 1: Load original dataset
df = pd.read_csv(
    "data/raw/Sample - Superstore.csv",
    encoding="latin1",
    dtype={"Postal Code": "string"}
)

# STEP 2: Identify postal codes with fewer than 5 characters
postal_lengths = df["Postal Code"].str.len()

low_codes = df[postal_lengths < 5]

print("=" * 55)
print("RETAIL ANALYTICS - POSTAL CODE INVESTIGATION")
print("=" * 55)

print("\n1. TOTAL AFFECTED RECORDS")
print("Affected records:", len(low_codes))

print("\n2. UNIQUE AFFECTED POSTAL CODES")
print(sorted(low_codes["Postal Code"].dropna().unique()))

print("\n3. POSTAL CODE FREQUENCY")
print(low_codes["Postal Code"].value_counts())

print("\n4. POSTAL CODE WITH CITY AND STATE")

location_details = (
    low_codes[
        ["Postal Code", "City", "State"]
    ]
    .drop_duplicates()
    .sort_values("Postal Code")
)

print(location_details.to_string(index=False))

print("\n5. POSTAL CODE DIGIT LENGTH DISTRIBUTION")

print(
    postal_lengths
    .value_counts()
    .sort_index()
)

print("\n6. POSTAL CODE QUALITY SUMMARY")

print("Missing postal codes:", df["Postal Code"].isna().sum())
print("Codes with fewer than 5 characters:", (postal_lengths < 5).sum())
print("Codes with more than 5 characters:", (postal_lengths > 5).sum())
print("Codes with exactly 5 characters:", (postal_lengths == 5).sum())

print("\nPOSTAL CODE INVESTIGATION COMPLETED!")
