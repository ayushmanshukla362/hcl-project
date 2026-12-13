-- ============================================================================
-- File: sales_queries.sql
-- Project: Sales Performance Dashboard
-- Purpose: Analytical Oracle SQL queries for sales KPIs, category/region
--          breakdowns, monthly trends, top 10 products, and ranking analysis.
-- Note: Expected outputs below are verified against data/cleaned_sales.csv
--       (9,993 records).
-- ============================================================================

-- 1. Basic SELECT: Preview the first 10 records
SELECT
    row_id,
    order_id,
    TO_CHAR(order_date, 'YYYY-MM-DD') AS order_date,
    category,
    region,
    product_name,
    sales,
    quantity
FROM sales_data
ORDER BY row_id
FETCH FIRST 10 ROWS ONLY;

-- 2. Basic SELECT with WHERE: High-value Technology orders in the West region
SELECT
    order_id,
    TO_CHAR(order_date, 'YYYY-MM-DD') AS order_date,
    customer_name,
    product_name,
    sales,
    profit
FROM sales_data
WHERE region = 'West'
  AND category = 'Technology'
  AND sales > 1000
ORDER BY sales DESC;

-- 3. Overall Business KPIs (Total Sales, Total Orders, Total Quantity, AOV)
SELECT
    ROUND(SUM(sales), 2)                             AS total_sales,
    ROUND(SUM(profit), 2)                            AS total_profit,
    COUNT(DISTINCT order_id)                         AS total_orders,
    SUM(quantity)                                    AS total_quantity_sold,
    ROUND(SUM(sales) / COUNT(DISTINCT order_id), 2)  AS avg_order_value
FROM sales_data;
/*
Expected Output:
TOTAL_SALES | TOTAL_PROFIT | TOTAL_ORDERS | TOTAL_QUANTITY_SOLD | AVG_ORDER_VALUE
2296919.49  | 286409.08    | 5009         | 37871               | 458.56
*/

-- 4. Sales and Profit by Product Category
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
/*
Expected Output:
CATEGORY        | ORDER_LINES | TOTAL_QUANTITY | TOTAL_SALES | TOTAL_PROFIT | SALES_SHARE_PCT
Technology      | 1847        | 6939           | 836154.03   | 145454.95    | 36.40
Furniture       | 2120        | 8026           | 741718.42   | 18463.33     | 32.29
Office Supplies | 6026        | 22906          | 719047.03   | 122490.80    | 31.30
*/

-- 5. Sales by Region
SELECT
    region,
    COUNT(DISTINCT order_id) AS unique_orders,
    SUM(quantity)            AS total_quantity,
    ROUND(SUM(sales), 2)     AS total_sales,
    ROUND(SUM(profit), 2)    AS total_profit
FROM sales_data
GROUP BY region
ORDER BY total_sales DESC;
/*
Expected Output:
REGION  | UNIQUE_ORDERS | TOTAL_QUANTITY | TOTAL_SALES | TOTAL_PROFIT
West    | 1611          | 12266          | 725457.82   | 108418.45
East    | 1401          | 10616          | 678499.87   | 91534.84
Central | 1175          | 8780           | 501239.89   | 39706.36
South   | 822           | 6209           | 391721.90   | 46749.43
*/

-- 6. Yearly Sales Summary
SELECT
    order_year,
    COUNT(DISTINCT order_id) AS unique_orders,
    SUM(quantity)            AS total_quantity,
    ROUND(SUM(sales), 2)     AS total_sales,
    ROUND(SUM(profit), 2)    AS total_profit
FROM sales_data
GROUP BY order_year
ORDER BY order_year;
/*
Expected Output:
ORDER_YEAR | UNIQUE_ORDERS | TOTAL_QUANTITY | TOTAL_SALES | TOTAL_PROFIT
2017       | 969           | 7579           | 483966.13   | 49556.03
2018       | 1038          | 7979           | 470532.51   | 61618.60
2019       | 1315          | 9837           | 609205.60   | 81795.17
2020       | 1687          | 12476          | 733215.26   | 93439.27
*/

-- 7. Monthly Sales Analysis (Chronological Trend)
SELECT
    TO_CHAR(order_date, 'YYYY-MM') AS year_month,
    COUNT(DISTINCT order_id)       AS total_orders,
    SUM(quantity)                  AS total_quantity,
    ROUND(SUM(sales), 2)           AS monthly_sales
FROM sales_data
GROUP BY TO_CHAR(order_date, 'YYYY-MM')
ORDER BY year_month;
/*
Sample Peak Months:
2020-11 -> 118,447.82
2019-12 ->  96,999.04
2020-09 ->  87,866.65
*/

-- 8. Top 10 Products by Revenue
-- (For Oracle 11g or earlier, wrap the ordered query and filter WHERE ROWNUM <= 10)
SELECT
    product_name,
    category,
    SUM(quantity)        AS units_sold,
    ROUND(SUM(sales), 2) AS total_revenue
FROM sales_data
GROUP BY product_name, category
ORDER BY total_revenue DESC
FETCH FIRST 10 ROWS ONLY;
/*
Expected Top 3:
1. Canon imageCLASS 2200 Advanced Copier                                   | Technology      | 20 | 61599.82
2. Fellowes PB500 Electric Punch Plastic Comb Binding Machine w/ Manual... | Office Supplies | 31 | 27453.38
3. Cisco TelePresence System EX90 Videoconferencing Unit                   | Technology      |  6 | 22638.48
*/

-- 9. Ranking Query using DENSE_RANK(): Rank Sub-Categories within each Category by Sales
SELECT
    category,
    sub_category,
    ROUND(SUM(sales), 2)  AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    DENSE_RANK() OVER (
        PARTITION BY category
        ORDER BY SUM(sales) DESC
    ) AS category_sales_rank
FROM sales_data
GROUP BY category, sub_category
ORDER BY category, category_sales_rank;

-- 10. Ranking Query using RANK(): Overall Region Ranking by Total Sales
SELECT
    region,
    ROUND(SUM(sales), 2) AS total_sales,
    RANK() OVER (ORDER BY SUM(sales) DESC) AS region_rank
FROM sales_data
GROUP BY region
ORDER BY region_rank;
