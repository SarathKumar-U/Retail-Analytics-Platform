
# Retail Analytics Platform

## Project Overview
An end-to-end retail sales analytics project focused on analyzing sales, profit, customers, products, and regional business performance.

## Technologies Used
- Python
- Pandas
- SQL
- SQLite
- Microsoft Power BI

## Project Structure
- `src/` - Python scripts for data inspection, cleaning, and analysis.
- `sql/` - SQL queries for business analysis.
- `data/` - Local datasets and database files (not included in this repository).
- `reports/` - Power BI reports (not included in this repository).

## Key Objectives
- Clean and validate retail sales data.
- Perform exploratory data analysis.
- Analyze business performance using SQL.
- Build interactive Power BI dashboards.

## Author
Sarath Kumar


---

## Project Results

### Key Business Metrics

| Metric | Result |
|---|---:|
| Total Records | 9,994 |
| Total Orders | 5,009 |
| Total Customers | 793 |
| Total Sales | $2.30M |
| Total Profit | $286K |
| Profit Margin | 12.47% |

### Dashboard Pages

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

---

## Skills Demonstrated

- Data Cleaning and Validation
- Exploratory Data Analysis (EDA)
- Python Data Analysis using Pandas
- SQL Queries and Business Analysis
- SQLite Database Management
- Interactive Dashboard Development using Power BI

---

## Power BI Dashboard Screenshots

### 1. Executive Overview
![Executive Overview](screenshots/executive-overview.png)

### 2. Product & Regional Analysis
![Product and Regional Analysis](screenshots/product-regional-analysis.png)

### 3. Customer & Discount Analysis
![Customer and Discount Analysis](screenshots/customer-discount-analysis.png)


---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/SarathKumar-U/Retail-Analytics-Platform.git
cd Retail-Analytics-Platform
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Python Scripts

Run the scripts from the project root directory:

```bash
python src/inspect_dataset.py
python src/clean_dataset.py
python src/data_quality_check.py
python src/eda_analysis.py
```

**Note:** Obtain the original Sample Superstore dataset separately and place it in the appropriate `data/raw/` folder before running scripts that require it. Check each script for its expected input path.

## Project Setup & Execution

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/SarathKumar-U/Retail-Analytics-Platform.git
cd Retail-Analytics-Platform
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the Dataset

Download the Sample Superstore dataset and place the original CSV file here:

```text
data/raw/Sample - Superstore.csv
```

The `data/raw/` and `data/processed/` folders are excluded from Git. Create them locally if they do not exist.

### 5. Run the Data Pipeline

Execute these scripts in order:

```bash
python src/inspect_dataset.py
python src/clean_dataset.py
python src/data_quality_check.py
python src/validate_data_types.py
python src/eda_analysis.py
python src/load_sqlite.py
python src/run_sql_analysis.py
```

This pipeline inspects, cleans and validates the dataset, performs exploratory analysis, creates the SQLite database and executes SQL business analyses.

### 6. Explore the Power BI Dashboard

Open the Power BI report in Power BI Desktop to explore the interactive dashboard.

**Note:** The Power BI `.pbix` file and dataset are not currently included in this repository.

