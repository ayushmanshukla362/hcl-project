-- ============================================================================
-- File: create_tables.sql
-- Project: Sales Performance Dashboard
-- Purpose: Create the main SALES_DATA table in Oracle SQL and document
--          how to import data/cleaned_sales.csv via Oracle SQL Developer.
-- ============================================================================

-- Drop existing table if re-running the script (optional)
-- DROP TABLE sales_data CASCADE CONSTRAINTS;

CREATE TABLE sales_data (
    row_id            NUMBER(10)      PRIMARY KEY,
    order_id          VARCHAR2(20)    NOT NULL,
    order_date        DATE            NOT NULL,
    ship_date         DATE            NOT NULL,
    ship_mode         VARCHAR2(25),
    customer_id       VARCHAR2(15)    NOT NULL,
    customer_name     VARCHAR2(50),
    segment           VARCHAR2(25),
    country_region    VARCHAR2(30),
    city              VARCHAR2(40),
    state             VARCHAR2(40),
    postal_code       VARCHAR2(15),
    region            VARCHAR2(20)    NOT NULL,
    product_id        VARCHAR2(25)    NOT NULL,
    category          VARCHAR2(30)    NOT NULL,
    sub_category      VARCHAR2(30),
    product_name      VARCHAR2(150)   NOT NULL,
    sales             NUMBER(12, 4)   NOT NULL,
    quantity          NUMBER(6)       NOT NULL,
    discount          NUMBER(5, 2),
    profit            NUMBER(12, 4),
    order_year        NUMBER(4),
    order_month       NUMBER(2),
    order_month_name  VARCHAR2(10),
    year_month        VARCHAR2(7),
    unit_price        NUMBER(10, 2),
    profit_margin_pct NUMBER(8, 2),
    shipping_days     NUMBER(5)
);

-- ============================================================================
-- HOW TO LOAD data/cleaned_sales.csv USING ORACLE SQL DEVELOPER
-- ============================================================================
-- 1. Open Oracle SQL Developer and connect to your Oracle database schema.
-- 2. Run this create_tables.sql script (F5) to create the SALES_DATA table.
-- 3. In the Connections panel on the left, expand Tables -> right-click SALES_DATA
--    and select "Import Data...".
-- 4. Browse and select: Sales_Performance_Dashboard/data/cleaned_sales.csv
-- 5. Verify Settings:
--      - Format: csv
--      - Encoding: UTF-8
--      - Header: Checked (Row 1 contains column names)
-- 6. Click Next -> Choose "Insert" as Import Method -> Click Next.
-- 7. Map each CSV column to the matching table column (order is identical).
-- 8. IMPORTANT FOR DATES:
--      For ORDER_DATE and SHIP_DATE, set the Format field to: YYYY-MM-DD
-- 9. Click Next -> Finish. Verify 9,993 rows are imported without errors.
-- 10. Run: SELECT COUNT(*) FROM sales_data;  (Expected: 9993)
-- ============================================================================
