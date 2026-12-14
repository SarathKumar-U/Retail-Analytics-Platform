# Retail Analytics Platform

## Project Overview

An end-to-end retail sales analytics project focused on analyzing sales, profitability, customer segments, products, discounts, and regional business performance.

The project uses Python, Pandas, SQL, SQLite, and Microsoft Power BI to transform raw retail data into meaningful business insights and interactive dashboards.

## Technologies Used

- Python
- Pandas
- SQL
- SQLite
- Microsoft Power BI

## Project Structure

```text
Retail-Analytics-Platform/
│
├── data/
│   ├── raw/                 # Original dataset (not included)
│   ├── processed/           # Cleaned dataset (not included)
│   └── database/            # SQLite database (not included)
│
├── src/
│   ├── inspect_dataset.py
│   ├── investigate_postal_codes.py
│   ├── clean_dataset.py
│   ├── data_quality_check.py
│   ├── validate_data_types.py
│   ├── eda_analysis.py
│   ├── load_sqlite.py
│   └── run_sql_analysis.py
│
├── sql/
│   └── retail_analysis.sql
│
├── reports/
│   └── retail_analytics_dashboard.pbix
│
├── screenshots/
│   ├── executive-overview.png
│   ├── product-regional-analysis.png
│   └── customer-discount-analysis.png
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Key Objectives

- Inspect, clean, and validate retail sales data.
- Perform exploratory data analysis using Python and Pandas.
- Analyze business performance using SQL.
- Store and query structured data using SQLite.
- Develop interactive Power BI dashboards.
- Identify sales trends, profitability patterns, and business opportunities.

## Project Results

### Key Business Metrics

| Metric | Result |
|---|---:|
| Total Records | 9,994 |
| Total Orders | 5,009 |
| Total Customers | 793 |
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Total Quantity Sold | 37,873 |
| Profit Margin | 12.47% |

### Key Business Insights

- Technology generates the highest total profit among the three product categories.
- The West region leads in both sales and profit.
- Furniture generates substantial sales but comparatively low profit.
- Tables are a loss-making sub-category.
- Higher discount levels are associated with negative average profits in this dataset.
- The Cubify CubeX 3D Printer Double Head Print is the highest loss-making product.

### Power BI Dashboard Pages

**1. Executive Overview**
- Monthly Sales Trend
- Region-wise Sales Performance
- Segment-wise Sales Distribution
- Category-wise Sales and Profit Analysis
- Sub-Category Sales Analysis
- Sales by Ship Mode

**2. Product & Regional Analysis**
- Regional Profitability
- Top 10 Products by Profit
- Top 10 Loss-Making Products
- Category and Sub-Category Analysis

**3. Customer & Discount Analysis**
- Top 10 Customers by Sales
- Customer-wise Order Count
- Discount vs Profit Analysis
- Segment-wise Profitability

### SQL Business Insights

| Category | Total Sales | Total Profit |
|---|---:|---:|
| Technology | $836,154.03 | $145,454.95 |
| Furniture | $741,999.80 | $18,451.27 |
| Office Supplies | $719,047.03 | $122,490.80 |

## Skills Demonstrated

- Data Cleaning and Validation
- Exploratory Data Analysis (EDA)
- Python Data Analysis using Pandas
- SQL Queries and Business Analysis
- SQLite Database Management
- Data Quality Checks
- Business Intelligence
- Interactive Dashboard Development using Power BI

## Power BI Dashboard Screenshots

### 1. Executive Overview

![Executive Overview](screenshots/executive-overview.png)

### 2. Product & Regional Analysis

![Product and Regional Analysis](screenshots/product-regional-analysis.png)

### 3. Customer & Discount Analysis

![Customer and Discount Analysis](screenshots/customer-discount-analysis.png)

---

## Download Interactive Power BI Report

[Download the Power BI Dashboard (.pbix)](reports/retail_analytics_dashboard.pbix)

Open the downloaded file using **Microsoft Power BI Desktop** to explore the interactive dashboard, filters, and visualizations.

## Installation & Setup

### 1. Clone the Repository

```powershell
git clone https://github.com/SarathKumar-U/Retail-Analytics-Platform.git
cd Retail-Analytics-Platform
```

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
```

### 3. Install Dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Add the Dataset

Download the Sample Superstore dataset and place the original CSV file at:

```text
data/raw/Sample - Superstore.csv
```

Create the `data/raw/` and `data/processed/` folders locally if they do not exist.

The original dataset, cleaned dataset, and SQLite database are excluded from this repository.

### 5. Run the Project Pipeline

Run these commands in order from the project root directory:

```powershell
.\.venv\Scripts\python.exe src\inspect_dataset.py
.\.venv\Scripts\python.exe src\investigate_postal_codes.py
.\.venv\Scripts\python.exe src\clean_dataset.py
.\.venv\Scripts\python.exe src\data_quality_check.py
.\.venv\Scripts\python.exe src\validate_data_types.py
.\.venv\Scripts\python.exe src\eda_analysis.py
.\.venv\Scripts\python.exe src\load_sqlite.py
.\.venv\Scripts\python.exe src\run_sql_analysis.py
```

### 6. Explore the Power BI Dashboard

Open `reports/retail_analytics_dashboard.pbix` using Microsoft Power BI Desktop to explore the interactive dashboard.

**Note:** The original dataset, processed dataset, and SQLite database are excluded from this repository. The interactive Power BI dashboard and its screenshots are included.