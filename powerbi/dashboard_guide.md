# Power BI Sales Performance Dashboard Guide

This guide explains how to import `data/cleaned_sales.csv` into **Microsoft Power BI Desktop** and build a clean, interactive one-page **Sales Performance Dashboard**.

> **Note:** Power BI Desktop is not installed in this environment, so a `.pbix` file is not pre-generated. Follow the exact steps and DAX measures below to build the dashboard in about 15–20 minutes.

---

## 1. Import the Cleaned Dataset

1. Open **Microsoft Power BI Desktop**.
2. Click **Home → Get Data → Text/CSV**.
3. Browse to `Sales_Performance_Dashboard/data/cleaned_sales.csv` and click **Open**.
4. In the preview window, verify that File Origin is **65001: Unicode (UTF-8)** and Delimiter is **Comma**, then click **Transform Data** (or **Load**).
5. In Power Query Editor (if you clicked Transform Data), verify column data types:
   - `Order Date`, `Ship Date` → **Date**
   - `Sales`, `Profit`, `Discount`, `Unit Price`, `Profit Margin %` → **Decimal Number**
   - `Row ID`, `Quantity`, `Order Year`, `Order Month`, `Shipping Days` → **Whole Number**
   - `Postal Code` → **Text** (so leading zeros are preserved)
6. Click **Close & Apply**.

---

## 2. Create DAX Measures

In **Report View**, right-click the `cleaned_sales` table in the **Data** pane → **New measure** and create each of the following 5 measures:

### 1) Total Sales
```dax
Total Sales = SUM(cleaned_sales[Sales])
```
*(Format as Currency `$`, 2 decimal places)*

### 2) Total Orders
```dax
Total Orders = DISTINCTCOUNT(cleaned_sales[Order ID])
```
*(Format as Whole Number with thousand separator)*

### 3) Total Quantity Sold
```dax
Total Quantity Sold = SUM(cleaned_sales[Quantity])
```
*(Format as Whole Number with thousand separator)*

### 4) Average Order Value
```dax
Average Order Value = DIVIDE([Total Sales], [Total Orders], 0)
```
*(Format as Currency `$`, 2 decimal places)*

### 5) Best-Selling Product
```dax
Best-Selling Product = 
VAR TopProductTable =
    TOPN(
        1,
        SUMMARIZE(
            cleaned_sales,
            cleaned_sales[Product Name],
            "ProductSales", [Total Sales]
        ),
        [ProductSales],
        DESC
    )
RETURN
    MAXX(TopProductTable, cleaned_sales[Product Name])
```

### Verification Values (All Filters Cleared)
Once created, your 5 KPI cards should display these exact values (matching Python and Oracle SQL):
- **Total Sales:** `$2,296,919.49`
- **Total Orders:** `5,009`
- **Total Quantity Sold:** `37,871`
- **Average Order Value:** `$458.56`
- **Best-Selling Product:** `Canon imageCLASS 2200 Advanced Copier`

---

## 3. Build the One-Page Dashboard Layout

### Top Row: Title & 5 KPI Cards
1. Add a **Text Box** at the top-left: `Sales Performance Dashboard` (Bold, 20pt).
2. Add **5 Card visuals** side-by-side across the top row, assigning one DAX measure to each card:
   - Card 1: `Total Sales`
   - Card 2: `Total Orders`
   - Card 3: `Total Quantity Sold`
   - Card 4: `Average Order Value`
   - Card 5: `Best-Selling Product` (reduce callout font size to ~16–18pt and enable text wrap so the full product name fits neatly).

---

### Left/Top Control Bar: 3 Interactive Slicers
Add **3 Slicer visuals** along the top-right or a clean left sidebar:
1. **Year Slicer:** Field = `Order Year` (Style: Dropdown or Tile/Buttons).
2. **Region Slicer:** Field = `Region` (Style: Dropdown or Vertical list).
3. **Product Category Slicer:** Field = `Category` (Style: Dropdown or Tile).

*All KPI cards and charts on the page respond automatically when any slicer is changed.*

---

### Main Grid: 5 Required Visualizations

1. **Monthly Sales Trend (Line Chart)**
   - **X-axis:** `Year_Month` (sort ascending by `Year_Month`, or use `Order Date` hierarchy Year + Month).
   - **Y-axis:** `Total Sales`
   - **Title:** `Monthly Sales Trend`

2. **Top 10 Products by Sales (Stacked/Clustered Bar Chart)**
   - **Y-axis:** `Product Name`
   - **X-axis:** `Total Sales`
   - **Filters Pane:** Drag `Product Name` to *Filters on this visual* → Filter type: **Top N** → Show items: **Top 10** → By value: `Total Sales` → Click **Apply filter**.
   - **Title:** `Top 10 Products by Sales`

3. **Sales by Category (Donut Chart)**
   - **Legend:** `Category`
   - **Values:** `Total Sales`
   - **Detail labels:** Category, Data value, Percent of total.
   - **Title:** `Sales by Category`

4. **Sales by Region (Clustered Bar Chart)**
   - **Y-axis:** `Region`
   - **X-axis:** `Total Sales`
   - **Title:** `Sales by Region`

5. **Quantity Sold by Category (Clustered Column Chart)**
   - **X-axis:** `Category`
   - **Y-axis:** `Total Quantity Sold`
   - **Data labels:** On.
   - **Title:** `Quantity Sold by Category`

---

## 4. Recommended Clean Formatting

- Use a light neutral canvas background (e.g., `#F4F6F9`) with white cards (`#FFFFFF`) and subtle borders or shadows.
- Use a consistent color palette (e.g., Navy `#1B365D`, Teal `#008080`, Slate `#4A6572`).
- Turn on **Data Labels** for Bar and Column charts for quick readability.
- Save the completed file as `Sales_Performance_Dashboard/powerbi/Sales_Performance_Dashboard.pbix`.
