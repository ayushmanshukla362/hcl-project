# Oracle SQL Queries Explanation

This document explains the database table design and key analytical queries in `sql/create_tables.sql` and `sql/sales_queries.sql`.

---

## 1. Table Design (`sql/create_tables.sql`)

Because this dataset is a flat transactional sales table (one row per order line item), a single table named **`SALES_DATA`** is clean, fast, and avoids unnecessary joins.

- **Primary Key:** `row_id` (`NUMBER(10)`) uniquely identifies each order line.
- **Dates:** `order_date` and `ship_date` use the Oracle `DATE` data type and are imported using the `YYYY-MM-DD` format from `data/cleaned_sales.csv`.
- **Numeric Precision:** `sales` and `profit` use `NUMBER(12, 4)` to preserve exact decimal values.

---

## 2. Important Analytical Queries (`sql/sales_queries.sql`)

### A. Overall Business KPIs (Query 3)
```sql
SELECT
    ROUND(SUM(sales), 2)                             AS total_sales,
    ROUND(SUM(profit), 2)                            AS total_profit,
    COUNT(DISTINCT order_id)                         AS total_orders,
    SUM(quantity)                                    AS total_quantity_sold,
    ROUND(SUM(sales) / COUNT(DISTINCT order_id), 2)  AS avg_order_value
FROM sales_data;
```
- **Why `COUNT(DISTINCT order_id)`?** A single customer order can contain multiple products (multiple rows). Using `DISTINCT order_id` counts unique orders (`5,009`) rather than order lines (`9,993`).
- **Expected Result:** Total Sales = `$2,296,919.49`, Total Orders = `5,009`, Total Quantity = `37,871`, Average Order Value = `$458.56`.

---

### B. Sales by Category with Percentage Share (Query 4)
```sql
SELECT
    category,
    COUNT(*)                                    AS order_lines,
    SUM(quantity)                               AS total_quantity,
    ROUND(SUM(sales), 2)                        AS total_sales,
    ROUND(SUM(profit), 2)                       AS total_profit,
    ROUND(SUM(sales) * 100 / SUM(SUM(sales)) OVER (), 2) AS sales_share_pct
FROM sales_data
GROUP BY category
ORDER BY total_sales DESC;
```
- Uses `GROUP BY category` to aggregate metrics per category and `SUM(SUM(sales)) OVER ()` (an analytic window function) to compute each category's percentage share of total revenue.
- **Expected Result:** Technology leads with `$836,154.03` (36.40%), followed by Furniture (`$741,718.42`) and Office Supplies (`$719,047.03`).

---

### C. Sales by Region (Query 5)
- Aggregates `COUNT(DISTINCT order_id)`, `SUM(quantity)`, `SUM(sales)`, and `SUM(profit)` grouped by `region`.
- **Expected Result:** West (`$725,457.82`) and East (`$678,499.87`) generate over 61% of total revenue.

---

### D. Monthly Sales Trend (Query 7)
```sql
SELECT
    TO_CHAR(order_date, 'YYYY-MM') AS year_month,
    COUNT(DISTINCT order_id)       AS total_orders,
    SUM(quantity)                  AS total_quantity,
    ROUND(SUM(sales), 2)           AS monthly_sales
FROM sales_data
GROUP BY TO_CHAR(order_date, 'YYYY-MM')
ORDER BY year_month;
```
- `TO_CHAR(order_date, 'YYYY-MM')` converts the Oracle `DATE` into a sortable `YYYY-MM` string so months appear in chronological order from `2017-01` to `2020-12`.

---

### E. Top 10 Products by Revenue (Query 8)
- Groups by `product_name` and `category`, sorts descending by `SUM(sales)`, and uses Oracle 12c+ `FETCH FIRST 10 ROWS ONLY` to return the top 10 products.
- **Top Product:** `Canon imageCLASS 2200 Advanced Copier` with `$61,599.82` in sales.

---

### F. Window Ranking Queries: `DENSE_RANK()` and `RANK()` (Queries 9 & 10)
```sql
SELECT
    category,
    sub_category,
    ROUND(SUM(sales), 2) AS total_sales,
    DENSE_RANK() OVER (
        PARTITION BY category
        ORDER BY SUM(sales) DESC
    ) AS category_sales_rank
FROM sales_data
GROUP BY category, sub_category
ORDER BY category, category_sales_rank;
```
- `PARTITION BY category` restarts the ranking (`1, 2, 3...`) inside each product category.
- `DENSE_RANK()` assigns consecutive rank numbers without gaps even if ties occur, making it ideal for leaderboards inside categories.
- Query 10 uses `RANK() OVER (ORDER BY SUM(sales) DESC)` to rank the four regions overall (`1 = West`, `2 = East`, `3 = Central`, `4 = South`).
