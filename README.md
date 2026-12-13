# Sales Performance Dashboard

A complete, end-to-end **Data Analytics** college project built using **Python (Pandas, NumPy, Matplotlib, Seaborn)**, **Oracle SQL**, and an interactive **Streamlit + Plotly** dashboard (with a **Microsoft Power BI** DAX & setup guide retained for compatibility).

---

## 1. Project Overview

Retail businesses generate large volumes of transactional data but often lack clear visibility into top-performing products, regional revenue drivers, and seasonal trends. This project cleans raw retail sales data, defines analytical Oracle SQL queries, and delivers an interactive one-page **Sales Performance Dashboard** with dynamic filters, 5 KPI cards, and 5 visualizations.

### Key Results (Verified from `data/cleaned_sales.csv`)
- **Total Sales:** `$2,296,919.49`
- **Total Profit:** `$286,409.08`
- **Total Unique Orders:** `5,009`
- **Total Quantity Sold:** `37,871`
- **Average Order Value (AOV):** `$458.56`
- **Best-Selling Product:** `Canon imageCLASS 2200 Advanced Copier` (`$61,599.82`)
- **Top Category:** `Technology` (`$836,154.03`, 36.40% of sales)
- **Top Region:** `West` (`$725,457.82`, 1,611 orders)

---

## 2. Technology Stack

- **Data Cleaning & EDA:** Python 3, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook
- **Database & Analytical Queries:** Oracle SQL (`sql/create_tables.sql`, `sql/sales_queries.sql`)
- **Interactive Dashboard:** Streamlit + Plotly (`dashboard/app.py`)
- **Power BI Compatibility:** Complete DAX measures and layout guide (`powerbi/dashboard_guide.md`)

---

## 3. Project Structure

```text
Sales_Performance_Dashboard/
│
├── data/
│   ├── raw_sales.csv            # Original Sample Superstore dataset (9,994 rows)
│   └── cleaned_sales.csv        # Cleaned, analysis-ready dataset (9,993 rows)
│
├── notebooks/
│   └── sales_analysis.ipynb     # Executed Python cleaning, quality report & EDA charts
│
├── dashboard/
│   └── app.py                   # Interactive Streamlit + Plotly Sales Performance Dashboard
│
├── sql/
│   ├── create_tables.sql        # Oracle table DDL & SQL Developer import guide
│   └── sales_queries.sql        # 10 analytical Oracle SQL queries + expected outputs
│
├── powerbi/
│   └── dashboard_guide.md       # Power BI Desktop import steps, DAX measures & layout
│
├── docs/
│   ├── problem_statement.md     # Problem statement & project objectives
│   ├── data_dictionary.md       # Column-by-column explanation (raw + derived)
│   ├── methodology.md           # Step-by-step analytics workflow
│   ├── sql_explanation.md       # Explanation of Oracle SQL queries & window functions
│   ├── insights.md              # Key business findings & recommendations
│   └── video_script.md          # 8–10 minute faculty presentation & live demo script
│
├── run_dashboard.bat            # Windows launcher for the Streamlit dashboard
├── run_project.bat              # Main project launcher (launches the dashboard)
├── requirements.txt             # Python dependencies
└── README.md
```

---

## 4. Dataset Information

- **Source:** Publicly available **Sample Superstore** retail sales CSV (`data/raw_sales.csv`)
- **Time Period:** January 2017 – December 2020
- **Cleaning Summary:**
  - `9,994` raw rows → `9,993` cleaned rows (1 duplicate order line removed)
  - `11` missing `Postal Code` values filled with `"Unknown"`
  - `Order Date` and `Ship Date` standardized from `DD/MM/YYYY` to ISO `YYYY-MM-DD`
  - Added derived columns: `Order Year`, `Order Month`, `Order Month Name`, `Year_Month`, `Unit Price`, `Profit Margin %`, `Shipping Days`

---

## 5. Installation & Execution

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run the Python Data Cleaning & EDA Notebook
Open `notebooks/sales_analysis.ipynb` in Jupyter Notebook or VS Code and click **Run All**. It inspects `data/raw_sales.csv`, prints the Data Quality Report, generates 5 EDA plots, and exports `data/cleaned_sales.csv`.

### Launch the Interactive Dashboard
Double-click **`run_project.bat`** (or **`run_dashboard.bat`**), or run from the terminal:
```bash
python -m streamlit run dashboard/app.py
```
The dashboard includes 5 KPI cards, 5 interactive Plotly charts, and 3 sidebar slicers (**Order Year**, **Region**, **Product Category**).

---

## 6. SQL Implementation & Testing Status

- `sql/create_tables.sql` defines the `SALES_DATA` table with Oracle-compatible data types (`NUMBER`, `VARCHAR2`, `DATE`) matching all 28 columns of `data/cleaned_sales.csv`.
- `sql/sales_queries.sql` provides 10 analytical queries using `WHERE`, `GROUP BY`, `ORDER BY`, `TO_CHAR`, `FETCH FIRST 10 ROWS ONLY`, `DENSE_RANK()`, and `RANK()`.
- **Testing Status:** Static syntax and logical validation were performed on both SQL scripts (column names, data types, string lengths, and aggregation logic verified against `cleaned_sales.csv`). **Actual Oracle Database execution was not performed** because Oracle Database / Oracle Free / Docker are not installed in this environment.

---

## 7. Power BI Compatibility Note

Power BI Desktop is not installed in this environment, so a `.pbix` file was not generated. The interactive **Streamlit + Plotly** dashboard (`dashboard/app.py`) implements the exact same 5 KPI cards, 5 charts, and 3 slicers, while `powerbi/dashboard_guide.md` retains the full DAX measures and layout steps if you later open Power BI Desktop.
