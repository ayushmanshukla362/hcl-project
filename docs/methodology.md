# Project Methodology

This project follows a structured four-stage Data Analytics pipeline, moving from raw CSV data to an interactive business intelligence dashboard.

---

## Step 1: Data Collection & Inspection
- Acquired the publicly available **Sample Superstore** retail sales CSV (`data/raw_sales.csv`, 9,994 records and 21 columns).
- Inspected the dataset structure, data types, and summary statistics in Python using `head()`, `info()`, and `describe()`.

---

## Step 2: Data Cleaning & Feature Engineering (Python)
Implemented in `notebooks/sales_analysis.ipynb` using **Pandas** and **NumPy**:
1. **Missing Value Handling:** Identified 11 missing `Postal Code` entries, formatted valid postal codes as 5-digit strings, and replaced missing values with `"Unknown"`.
2. **Duplicate Detection & Removal:** Checked both full-row duplicates and content duplicates (ignoring `Row ID`). Identified and removed **1 duplicate record**, reducing the dataset from 9,994 to **9,993 clean records**.
3. **Date Standardization:** Converted `Order Date` and `Ship Date` from `DD/MM/YYYY` strings into proper `datetime` objects, and exported them in ISO `YYYY-MM-DD` format.
4. **Numeric Validation:** Verified that all `Sales` (> 0), `Quantity` (> 0), and `Discount` (0 to 1) values were valid. Confirmed that negative `Profit` values represent genuine loss-making orders and retained them.
5. **Text Consistency:** Stripped extra whitespace from categorical columns (`Category`, `Region`, `Segment`, `Sub-Category`) and confirmed consistent naming.
6. **Feature Engineering:** Created `Order Year`, `Order Month`, `Order Month Name`, `Year_Month`, `Unit Price`, `Profit Margin %`, and `Shipping Days`.
7. **Export & Quality Report:** Generated a Before-vs-After Data Quality Report and exported `data/cleaned_sales.csv`.

---

## Step 3: Exploratory Data Analysis (Python)
Using **Matplotlib** and **Seaborn**, generated 5 exploratory charts to inspect:
- Monthly sales trends (2017–2020)
- Total sales by product category
- Total sales by region
- Top 10 best-selling products by revenue
- Total quantity sold by category

---

## Step 4: Database Storage & Analytical Querying (Oracle SQL)
Implemented in `sql/create_tables.sql` and `sql/sales_queries.sql`:
- Designed a single normalized `SALES_DATA` table matching the 28 columns of `cleaned_sales.csv`.
- Documented the Oracle SQL Developer CSV import steps.
- Wrote 10 analytical SQL queries covering KPIs, `GROUP BY` aggregations, `TO_CHAR` monthly trends, `FETCH FIRST 10 ROWS ONLY`, and window ranking functions (`RANK()` and `DENSE_RANK()`).
- Verified that SQL results match Python calculations exactly.

---

## Step 5: Interactive Visualization (Microsoft Power BI)
Documented in `powerbi/dashboard_guide.md`:
- Defined 5 DAX measures (`Total Sales`, `Total Orders`, `Total Quantity Sold`, `Average Order Value`, `Best-Selling Product`).
- Designed a one-page executive dashboard featuring 5 KPI cards, 5 interactive charts, and 3 slicers (`Order Year`, `Region`, `Category`).
