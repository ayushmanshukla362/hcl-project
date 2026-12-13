# Project Explanation Video Script (8–10 Minutes)

**Presenter:** Second-Year B.Tech Student  
**Target Audience:** College Faculty / Project Evaluators  
**Total Duration:** ~9 minutes  

---

## Pre-Recording Checklist
Before hitting record, prepare these windows so you can switch smoothly during the live demonstration:
1. Folder `Sales_Performance_Dashboard/data/` (with `raw_sales.csv` ready to preview).
2. Jupyter Notebook (`notebooks/sales_analysis.ipynb`) executed with all outputs and charts visible.
3. `sql/create_tables.sql` and `sql/sales_queries.sql` open in VS Code (or Oracle SQL Developer if connected to a lab Oracle instance).
4. The interactive **Sales Performance Dashboard** running in your browser via `run_project.bat`.

---

## 1. Introduction & Problem Statement (0:00 – 1:00)
- **What to show on screen:** `README.md` or `docs/problem_statement.md` in VS Code.
- **What to explain:** Who you are, the project title, and why businesses need sales analytics.
- **Narration:**
  > "Hello everyone. I am a second-year B.Tech student, and today I am presenting my Data Analytics project: the **Sales Performance Dashboard**.  
  > Retail businesses generate thousands of sales transactions every month, but raw CSV files alone don't tell managers which products sell best, which regions are most profitable, or how sales change over time.  
  > The goal of this project is to take raw retail sales data, clean and analyze it using **Python**, model and query it using **Oracle SQL**, and present the results in an interactive **Sales Performance Dashboard**."

---

## 2. Dataset & Columns (1:00 – 2:00)
- **What to show on screen:** *(Live Demo Step 1)* Open `data/raw_sales.csv` and briefly show `docs/data_dictionary.md`.
- **What to explain:** Where the dataset comes from, row/column count, and key columns.
- **Narration:**
  > "For the dataset, we used the publicly available **Sample Superstore** retail sales dataset, covering four years of transactions from 2017 to 2020.  
  > As you can see in `raw_sales.csv`, it contains **9,994 rows and 21 columns**, including `Order ID`, `Order Date`, `Ship Date`, `Region`, `Category`, `Sub-Category`, `Product Name`, `Sales`, `Quantity`, `Discount`, and `Profit`.  
  > Notice that `Order Date` is stored in `DD/MM/YYYY` format and there are a few missing `Postal Code` values, which we clean in Python."

---

## 3. Python Data Cleaning Process (2:00 – 3:30)
- **What to show on screen:** *(Live Demo Step 2)* Switch to `notebooks/sales_analysis.ipynb` and scroll through Sections 1 to 9 (`head()`, `info()`, missing values, duplicates, date conversion, Data Quality Report).
- **What to explain:** Each cleaning step and the Before-vs-After Data Quality Report.
- **Narration:**
  > "Next, let's look at `notebooks/sales_analysis.ipynb`.  
  > We load `raw_sales.csv` using Pandas and inspect it with `head()`, `info()`, and `describe()`.  
  > First, we identify **11 missing Postal Codes** and fill them cleanly as `'Unknown'`.  
  > Second, we check for duplicates ignoring `Row ID`, find **1 duplicate order line**, and remove it—bringing the dataset from 9,994 to **9,993 clean rows**.  
  > Third, we convert `Order Date` and `Ship Date` into proper datetime objects, validate that `Sales` and `Quantity` are strictly positive, strip extra spaces from `Category` and `Region`, and engineer helper columns like `Order Year`, `Year_Month`, `Unit Price`, and `Profit Margin %`.  
  > Finally, our Data Quality Report confirms zero missing values and zero duplicates, and exports `data/cleaned_sales.csv`."

---

## 4. Exploratory Data Analysis (EDA) in Python (3:30 – 4:30)
- **What to show on screen:** Scroll to Section 10 of `notebooks/sales_analysis.ipynb` showing the 5 Matplotlib/Seaborn charts.
- **What to explain:** What each exploratory chart reveals.
- **Narration:**
  > "Before building the interactive dashboard, we created five exploratory charts using Matplotlib and Seaborn.  
  > The monthly line chart shows recurring seasonal spikes in November and December.  
  > The category and region bar charts show that **Technology** is the top revenue category and **West** is the top region.  
  > And the Top 10 products chart highlights our #1 product, the **Canon imageCLASS 2200 Advanced Copier**."

---

## 5. Oracle SQL Implementation (4:30 – 6:00)
- **What to show on screen:** *(Live Demo Step 3)* Show `sql/create_tables.sql` and `sql/sales_queries.sql` (and `docs/sql_explanation.md`).
- **What to explain:** Table structure, `GROUP BY`, `COUNT(DISTINCT order_id)`, `TO_CHAR`, and `DENSE_RANK()`.
- **Narration:**
  > "In the `sql/` folder, we designed our Oracle database layer.  
  > `create_tables.sql` creates the `SALES_DATA` table with Oracle data types (`NUMBER`, `VARCHAR2`, `DATE`) matching all 28 columns of `cleaned_sales.csv`, along with SQL Developer import instructions.  
  > In `sales_queries.sql`, we wrote 10 analytical queries: overall KPIs using `COUNT(DISTINCT order_id)` so multi-line orders aren't double-counted, category and region summaries with `GROUP BY`, monthly trends using `TO_CHAR(order_date, 'YYYY-MM')`, Top 10 products using `FETCH FIRST 10 ROWS ONLY`, and window ranking queries using `DENSE_RANK()` and `RANK()`.  
  > Every query's logic and expected output is cross-verified against our Python results."

---

## 6. Interactive Dashboard Live Demonstration (6:00 – 7:45)
- **What to show on screen:** *(Live Demo Step 4)* Double-click `run_project.bat` (or switch to the running Streamlit + Plotly dashboard in the browser).
- **What to explain:** The 5 KPI cards, 5 Plotly charts, and live filtering with the 3 slicers.
- **Narration:**
  > "Now let's launch the interactive dashboard using `run_project.bat`, which starts our **Streamlit and Plotly** dashboard (`dashboard/app.py`).  
  > Across the top, we have five dynamic KPI cards: **Total Sales ($2,296,919.49)**, **Total Orders (5,009)**, **Total Quantity Sold (37,871)**, **Average Order Value ($458.56)**, and **Best-Selling Product (Canon imageCLASS 2200 Advanced Copier)**.  
  > Below, we have five interactive charts: Monthly Sales Trend, Sales by Product Category donut chart, Top 10 Products by Sales, Sales by Region, and Quantity Sold by Category.  
  > *(Click sidebar filters live)* Watch what happens when I filter the sidebar slicers—for example, selecting **Region = West** and **Order Year = 2020**. Every KPI card and all five charts recalculate immediately from `cleaned_sales.csv`.  
  > We also included `powerbi/dashboard_guide.md` with exact DAX measures so the same layout can be recreated in Power BI Desktop anytime."

---

## 7. Key Business Insights (7:45 – 8:30)
- **What to show on screen:** Reset filters to show full data, or show `docs/insights.md`.
- **What to explain:** Top 3 actionable insights from the data.
- **Narration:**
  > "Three major business insights emerge from our analysis:  
  > First, **Technology** leads in both revenue (`$836K`) and profit (`$145K`), while **Office Supplies** leads in unit volume (`22,906` units).  
  > Second, **Furniture** generates `$741K` in sales but only `$18.4K` in profit—a thin 2.5% margin—mainly due to heavy discounting on Tables.  
  > Third, **West and East** together drive over 61% of total revenue, and sales consistently peak in Q4 (September through December)."

---

## 8. Conclusion & Future Improvements (8:30 – 9:15)
- **What to show on screen:** Full dashboard or `README.md`.
- **What to explain:** Summary of the end-to-end project and future enhancements.
- **Narration:**
  > "To conclude, this project delivers a complete, reproducible Data Analytics workflow—from raw CSV cleaning in Python, structured querying in Oracle SQL, to an interactive dashboard in Streamlit and Plotly.  
  > As future improvements, we can connect the dashboard directly to a live Oracle database, add profit-margin alerts for heavily discounted items, or perform customer segmentation.  
  > Thank you for your time, and I am happy to answer any questions."
