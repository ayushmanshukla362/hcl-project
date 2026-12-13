# Final Project Submission Summary: Sales Performance Dashboard

**Student:** Ayushman Shukla (Second-Year B.Tech)  
**GitHub Repository:** https://github.com/ayushmanshukla362/hcl-project  
**Presentation / Explanation Video:** https://drive.google.com/file/d/1EVM2XkRxXz-6oEKKwNQmhymaR676eo_a/view?usp=sharing  

---

## 1. Project Overview

The **Sales Performance Dashboard** is an end-to-end Data Analytics project designed to transform raw retail sales transactions into actionable business insights. Using **Python** for data cleaning and exploratory analysis, **Oracle SQL** for structured querying, and an interactive **Streamlit + Plotly** dashboard (with a **Power BI** DAX guide for compatibility), the project tracks key revenue, order, regional, and product-level metrics.

---

## 2. Technology Stack

- **Data Cleaning & EDA:** Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook
- **Database & Querying:** Oracle SQL (`sql/create_tables.sql`, `sql/sales_queries.sql`)
- **Interactive Dashboard:** Streamlit + Plotly (`dashboard/app.py`)
- **Power BI Compatibility:** DAX Measures & Setup Guide (`powerbi/dashboard_guide.md`)

---

## 3. Dataset Summary

- **Source:** Publicly available **Sample Superstore** retail sales dataset (`data/raw_sales.csv`)
- **Time Period:** January 2017 – December 2020
- **Data Cleaning (`notebooks/sales_analysis.ipynb`):**
  - Inspected `9,994` raw records across `21` columns.
  - Handled `11` missing `Postal Code` values by labeling them `"Unknown"`.
  - Removed `1` duplicate order line, resulting in **`9,993` clean records**.
  - Standardized `Order Date` and `Ship Date` from `DD/MM/YYYY` to ISO `YYYY-MM-DD`.
  - Added derived columns (`Order Year`, `Order Month`, `Order Month Name`, `Year_Month`, `Unit Price`, `Profit Margin %`, `Shipping Days`) and exported `data/cleaned_sales.csv`.

---

## 4. Key Results & Business Insights

| Metric | Value |
| :--- | :--- |
| **Total Sales** | `$2,296,919.49` (`$2.30M`) |
| **Total Profit** | `$286,409.08` |
| **Total Unique Orders** | `5,009` |
| **Total Quantity Sold** | `37,871` |
| **Average Order Value (AOV)** | `$458.56` |
| **Best-Selling Product** | `Canon imageCLASS 2200 Advanced Copier` (`$61,599.82`) |
| **Top Category** | `Technology` (`$836,154.03`, 36.40% of sales) |
| **Top Region** | `West` (`$725,457.82`, 1,611 orders) |

- **Category Performance:** `Technology` leads in both revenue and profit (`$145,454.95`), `Office Supplies` leads in unit volume (`22,906` units), and `Furniture` has a thin profit margin (`~2.49%`) due to heavy discounting on `Tables`.
- **Regional Performance:** `West` and `East` together generate over `61%` of total sales.
- **Seasonality:** Sales grew `+51.5%` from 2017 to 2020, with strong recurring Q4 peaks in November and December.

---

## 5. Project Deliverables & Links

- **Source Code & Documentation (GitHub):** https://github.com/ayushmanshukla362/hcl-project
- **Project Explanation Video (Google Drive):** https://drive.google.com/file/d/1EVM2XkRxXz-6oEKKwNQmhymaR676eo_a/view?usp=sharing
- **Quick Launch (Local):** Double-click `run_project.bat` or run `python -m streamlit run dashboard/app.py`.
