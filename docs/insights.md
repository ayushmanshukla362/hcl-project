# Key Business Insights

All findings below are derived directly from the cleaned Sample Superstore dataset (`data/cleaned_sales.csv`, **9,993 records** spanning **January 2017 – December 2020**) and cross-verified across Python and Oracle SQL.

---

## 1. Overall Sales & Order Performance
- **Total Sales:** `$2,296,919.49`
- **Total Profit:** `$286,409.08` (overall profit margin of ~12.47%)
- **Total Unique Orders:** `5,009`
- **Total Quantity Sold:** `37,871` units
- **Average Order Value (AOV):** `$458.56`

---

## 2. Category Performance: Revenue vs. Volume vs. Profit
| Category | Total Sales | Share of Sales | Total Profit | Quantity Sold |
| :--- | ---: | ---: | ---: | ---: |
| **Technology** | `$836,154.03` | 36.40% | `$145,454.95` | 6,939 |
| **Furniture** | `$741,718.42` | 32.29% | `$18,463.33` | 8,026 |
| **Office Supplies** | `$719,047.03` | 31.30% | `$122,490.80` | 22,906 |

- **Technology is the #1 revenue and profit driver**, generating `$836,154.03` in sales and `$145,454.95` in profit despite having the lowest unit volume (`6,939` units).
- **Office Supplies drives the highest unit volume** (`22,906` units — over 60% of all items sold) with strong profitability (`$122,490.80`).
- **Furniture has a profitability bottleneck:** Although Furniture generates `$741,718.42` in revenue (32.29% of total sales), it earns only `$18,463.33` in profit (a ~2.49% margin) due to heavy discounting and high-cost items like `Tables`.

---

## 3. Regional Performance
| Region | Total Sales | Total Profit | Unique Orders | Quantity Sold |
| :--- | ---: | ---: | ---: | ---: |
| **West** | `$725,457.82` | `$108,418.45` | 1,611 | 12,266 |
| **East** | `$678,499.87` | `$91,534.84` | 1,401 | 10,616 |
| **Central** | `$501,239.89` | `$39,706.36` | 1,175 | 8,780 |
| **South** | `$391,721.90` | `$46,749.43` | 822 | 6,209 |

- **West and East dominate sales**, together contributing `$1,403,957.69` (**61.12%** of total revenue).
- **Central lags in profitability:** Central generates more revenue than South (`$501K` vs. `$392K`), yet produces lower total profit (`$39,706.36` vs. `$46,749.43`), indicating higher discounting or lower-margin product mix in the Central region.

---

## 4. Yearly Growth & Seasonal Trends
- **Consistent Multi-Year Growth:** Annual sales grew from `$483,966.13` (2017) and `$470,532.51` (2018) to `$609,205.60` (2019) and **`$733,215.26` (2020)** — a **+51.5% increase** from 2017 to 2020.
- **Strong Q4 Seasonality:** Monthly sales consistently spike in **September, November, and December**, with **November 2020 (`$118,447.82`)** and **December 2019 (`$96,999.04`)** as the two highest-grossing months, while **January and February** are the slowest months (e.g., February 2017 at `$4,519.89`).

---

## 5. Best-Selling Products
- **#1 Best-Selling Product:** `Canon imageCLASS 2200 Advanced Copier` generated **`$61,599.82`** from just 20 units sold — more than double the #2 product (`Fellowes PB500 Electric Punch Plastic Comb Binding Machine`, `$27,453.38`).
- High-ticket copiers, binding machines, videoconferencing units, and ergonomic chairs make up the Top 10 revenue list, showing that high unit-price items drive top-line revenue even at low quantities.

---

## 6. Actionable Recommendations
1. **Review Furniture Discounting:** Audit discounts on `Tables` and `Bookcases` to improve Furniture's thin 2.49% profit margin.
2. **Investigate Central Region Margins:** Replicate West/East pricing and discount discipline in the Central region.
3. **Prepare Inventory for Q4:** Increase stock and promotional focus ahead of the September–December peak season.
4. **Bundle High-Margin Technology:** Pair top-selling copiers and phones with Office Supplies accessories to raise Average Order Value further.
