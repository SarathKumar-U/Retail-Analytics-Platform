
import pandas as pd

# STEP 1: Load cleaned dataset
df = pd.read_csv(
    "data/processed/superstore_cleaned.csv",
    dtype={"Postal Code": str}
)

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print("=" * 65)
print("RETAIL ANALYTICS - EXPLORATORY DATA ANALYSIS")
print("=" * 65)

# STEP 2: Overall business KPIs
print("\n1. OVERALL BUSINESS PERFORMANCE")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_quantity = df["Quantity"].sum()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Total Quantity Sold: {total_quantity:,}")
print(f"Profit Margin: {profit_margin:.2f}%")

# STEP 3: Category-wise performance
print("\n2. CATEGORY-WISE PERFORMANCE")

category = (
    df.groupby("Category")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    )
    .sort_values("Sales", ascending=False)
)

print(category.round(2))

# STEP 4: Sub-category-wise performance
print("\n3. SUB-CATEGORY-WISE PERFORMANCE")

subcategory = (
    df.groupby("Sub-Category")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    )
    .sort_values("Sales", ascending=False)
)

print(subcategory.round(2))

# STEP 5: Region-wise performance
print("\n4. REGION-WISE PERFORMANCE")

region = (
    df.groupby("Region")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .sort_values("Profit", ascending=False)
)

print(region.round(2))

# STEP 6: Segment-wise performance
print("\n5. CUSTOMER SEGMENT ANALYSIS")

segment = (
    df.groupby("Segment")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique"),
        Customers=("Customer ID", "nunique")
    )
    .sort_values("Sales", ascending=False)
)

print(segment.round(2))

# STEP 7: Ship mode analysis
print("\n6. SHIPPING MODE ANALYSIS")

ship_mode = (
    df.groupby("Ship Mode")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique")
    )
    .sort_values("Sales", ascending=False)
)

print(ship_mode.round(2))

# STEP 8: Loss-making product analysis
print("\n7. LOSS-MAKING PRODUCTS")

product = (
    df.groupby(["Product ID", "Product Name"])
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

loss_products = (
    product[product["Profit"] < 0]
    .sort_values("Profit")
)

print("Number of loss-making products:", len(loss_products))
print("\nTop 10 products with highest losses:")
print(loss_products.head(10).round(2).to_string())

# STEP 9: Discount vs profit analysis
print("\n8. DISCOUNT VS PROFIT ANALYSIS")

discount_analysis = (
    df.groupby("Discount")
    .agg(
        Total_Sales=("Sales", "sum"),
        Average_Profit=("Profit", "mean"),
        Total_Profit=("Profit", "sum"),
        Transactions=("Profit", "count")
    )
    .sort_index()
)

print(discount_analysis.round(2))

# STEP 10: Monthly sales trend
print("\n9. MONTHLY SALES TREND")

df["Order Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = (
    df.groupby("Order Month")["Sales"]
    .sum()
    .sort_index()
)

print("\nMonthly sales in chronological order:")
print(monthly_sales.round(2).to_string())

print("\nTop 10 months by sales:")

top_months = monthly_sales.sort_values(
    ascending=False
).head(10)

print(top_months.round(2).to_string())

print("\n" + "=" * 65)
print("EXPLORATORY DATA ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 65)
