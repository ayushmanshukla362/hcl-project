# Data Dictionary

## Dataset Source
- **Original File:** `data/raw_sales.csv` (9,994 rows, 21 columns)
- **Cleaned File:** `data/cleaned_sales.csv` (9,993 rows, 28 columns)
- **Source:** Publicly available **Sample Superstore** retail sales dataset (widely used on Kaggle and Tableau for retail analytics).
- **Time Period Covered:** January 2017 to December 2020.

---

## 1. Original Columns (from `raw_sales.csv`)

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `Row ID` | Integer | Unique sequential identifier for each row in the dataset. |
| `Order ID` | String | Unique identifier for each customer order (one order can contain multiple product lines). |
| `Order Date` | Date | Date when the order was placed (standardized from `DD/MM/YYYY` to `YYYY-MM-DD`). |
| `Ship Date` | Date | Date when the order was shipped (standardized to `YYYY-MM-DD`). |
| `Ship Mode` | String | Shipping tier selected (`Standard Class`, `Second Class`, `First Class`, `Same Day`). |
| `Customer ID` | String | Unique identifier assigned to each customer. |
| `Customer Name` | String | Full name of the customer. |
| `Segment` | String | Customer segment (`Consumer`, `Corporate`, `Home Office`). |
| `Country/Region` | String | Country where the order was placed (`United States`). |
| `City` | String | Customer city. |
| `State` | String | Customer state. |
| `Postal Code` | String | 5-digit postal code (11 missing values in raw data filled with `Unknown`). |
| `Region` | String | Sales region (`West`, `East`, `Central`, `South`). |
| `Product ID` | String | Unique identifier for each product. |
| `Category` | String | High-level product category (`Technology`, `Furniture`, `Office Supplies`). |
| `Sub-Category` | String | Detailed product sub-category (e.g., `Phones`, `Chairs`, `Storage`, `Binders`). |
| `Product Name` | String | Full name of the product sold. |
| `Sales` | Float | Total sales revenue (in USD) for the order line. |
| `Quantity` | Integer | Number of units sold in the order line. |
| `Discount` | Float | Discount applied to the order line (0.00 to 0.80, i.e., 0% to 80%). |
| `Profit` | Float | Net profit or loss (in USD) earned on the order line. |

---

## 2. Derived Columns (Added in `cleaned_sales.csv`)

| Column Name | Data Type | Formula / Description |
| :--- | :--- | :--- |
| `Order Year` | Integer | Four-digit year extracted from `Order Date` (2017–2020). |
| `Order Month` | Integer | Month number (1–12) extracted from `Order Date`. |
| `Order Month Name` | String | Three-letter month abbreviation (`Jan`–`Dec`). |
| `Year_Month` | String | Year and month formatted as `YYYY-MM` for chronological trend charts. |
| `Unit Price` | Float | Calculated as `Sales / Quantity`, rounded to 2 decimal places. |
| `Profit Margin %` | Float | Calculated as `(Profit / Sales) * 100`, rounded to 2 decimal places. |
| `Shipping Days` | Integer | Number of days between `Order Date` and `Ship Date`. |
