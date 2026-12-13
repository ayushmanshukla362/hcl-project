# Problem Statement & Project Objectives

## 1. Problem Statement

Retail businesses generate thousands of sales transactions across multiple product categories, regions, and customer segments. Without structured data cleaning, centralized querying, and visual reporting, decision-makers struggle to answer fundamental business questions:

- Which products and categories generate the highest revenue and profit?
- Which geographic regions are performing well and which are underperforming?
- How do sales fluctuate month-to-month and year-over-year?
- What is the average order value and overall sales volume?

Raw sales CSV files often contain formatting inconsistencies (such as non-standard date formats), missing fields, or duplicate line items that can distort calculations if analysed directly.

---

## 2. Project Objectives

The objective of this project is to build an end-to-end **Sales Performance Analytics** workflow suitable for retail decision-making:

1. **Data Cleaning & Preparation (Python):** Load raw retail sales data, inspect data quality, handle missing values and duplicates, standardize date formats, validate numeric values, and export a clean, analysis-ready CSV.
2. **Exploratory Data Analysis (Python):** Compute core business KPIs and create exploratory charts using Pandas, NumPy, Matplotlib, and Seaborn to understand trends before building the dashboard.
3. **Structured Querying (Oracle SQL):** Design a clean relational table (`SALES_DATA`), import the cleaned dataset via Oracle SQL Developer, and write analytical SQL queries using aggregations, date formatting, filtering, and window ranking functions (`RANK()`, `DENSE_RANK()`).
4. **Interactive Dashboarding (Microsoft Power BI):** Build a one-page interactive Power BI dashboard with 5 KPI cards, 5 visualizations, and 3 dynamic slicers (`Order Year`, `Region`, `Category`) that allow stakeholders to slice and explore sales performance effortlessly.
5. **Cross-Tool Verification:** Ensure that all KPIs and summary metrics calculated in Python, Oracle SQL, and Power BI agree 100%.
