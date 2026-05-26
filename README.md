# Data Analytics Project 3: SQL Data Analysis

This repository completes DecodeLabs Data Analytics Project 3 using SQL to turn an ecommerce orders dataset into business-ready insights.

## Project Goal

Use SQL queries to extract insights from a dataset with:

- `SELECT` queries
- `WHERE` filtering
- `ORDER BY` sorting
- `GROUP BY` analysis
- Aggregations such as `COUNT`, `SUM`, and `AVG`

## Dataset

File: `data/raw/ecommerce_orders.xlsx`  
Format: Excel workbook  
Rows: 1,200 ecommerce order records  
Main fields: order date, product, quantity, unit price, payment method, order status, coupon code, referral source, and total price.

## Repository Structure

```text
data-analytics-project-3-sql/
  data/
    raw/ecommerce_orders.xlsx
    processed/ecommerce_orders_clean.csv
  database/ecommerce_orders.db
  outputs/sql_results/
  reports/executive_sql_insights.md
  sql/analysis_queries.sql
  src/run_sql_analysis.py
  README.md
  requirements.txt
```

## How to Run

```bash
pip install -r requirements.txt
python src/run_sql_analysis.py
```

The script creates a SQLite database, runs the SQL questions in `sql/analysis_queries.sql`, exports result CSVs, and writes a concise insight report.

## Investor-Facing Insight

The strongest commercial signal in this dataset is that revenue is shaped by product mix, order status, and acquisition channel. The project does not only answer SQL questions; it shows how SQL can support practical decisions around merchandising, campaign focus, customer checkout behavior, and order completion.

