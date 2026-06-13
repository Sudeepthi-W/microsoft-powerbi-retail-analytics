# Power BI Build Guide

## 1. Load CSV Tables

Load these files from `data/raw/`:

| File | Power BI Table Name |
| --- | --- |
| `fact_sales.csv` | `Fact Sales` |
| `dim_calendar.csv` | `Dim Calendar` |
| `dim_product.csv` | `Dim Product` |
| `dim_customer.csv` | `Dim Customer` |
| `dim_store.csv` | `Dim Store` |
| `fact_targets.csv` | `Fact Targets` |

## 2. Model Relationships

Create these one-to-many relationships for the sales model:

| From Table | From Column | To Table | To Column | Direction |
| --- | --- | --- | --- | --- |
| `Dim Calendar` | `date` | `Fact Sales` | `order_date` | Single |
| `Dim Product` | `product_id` | `Fact Sales` | `product_id` | Single |
| `Dim Customer` | `customer_id` | `Fact Sales` | `customer_id` | Single |
| `Dim Store` | `store_id` | `Fact Sales` | `store_id` | Single |

Keep `Fact Targets` disconnected from the physical model. The target measures in `powerbi/DAX/measures.dax` use `TREATAS` to apply the current month, category, and region filters to the target table. This avoids many-to-many relationships on non-unique fields such as `year_month`, `category`, and `region`.

## 3. Data Types

Use the following important data types:

| Table | Column | Type |
| --- | --- | --- |
| `Dim Calendar` | `date` | Date |
| `Fact Sales` | `order_date` | Date |
| `Fact Sales` | `quantity` | Whole number |
| `Fact Sales` | `unit_price`, `gross_sales`, `discount_amount`, `net_sales`, `unit_cost`, `cogs`, `profit` | Decimal number |
| `Fact Targets` | `sales_target`, `profit_target` | Decimal number |

## 4. DAX Measures

Create a display folder named `Measures`, then paste the measures from:

```text
powerbi/DAX/measures.dax
```

Format currency measures as USD or your preferred currency. Format percentage measures with one decimal place.

## 5. Report Pages

### Executive Overview

Recommended visuals:

- KPI cards: `Total Sales`, `Total Profit`, `Profit Margin %`, `Total Orders`, `Sales Target Attainment %`.
- Line chart: `Dim Calendar[year_month]` by `Total Sales` and `Sales LY`.
- Bar chart: `Dim Product[category]` by `Total Sales`.
- Matrix: `Dim Store[region]`, `Dim Store[channel]`, `Total Sales`, `Total Profit`, `Profit Margin %`.
- Slicer: year, region, category, segment.

### Product Performance

Recommended visuals:

- Bar chart: product name by `Total Sales`.
- Scatter chart: `Total Sales` vs `Profit Margin %` by product.
- Matrix: category, subcategory, product, units, sales, profit, discount percent.
- Slicer: category and year.

### Customer Insights

Recommended visuals:

- Donut chart: `Dim Customer[segment]` by `Total Sales`.
- Bar chart: `Dim Customer[industry]` by `Total Sales`.
- KPI cards: `Active Customers`, `Repeat Customer Rate`, `Average Order Value`.
- Table: top customers by sales and profit.

### Store and Region

Recommended visuals:

- Filled map or bar chart: country or region by `Total Sales`.
- Bar chart: channel by `Total Sales` and `Profit Margin %`.
- Matrix: store, region, sales target variance, target attainment.
- Slicer: channel and region.

## 6. Suggested Insights To Look For

- Which category contributes the most revenue and which contributes the most profit.
- Whether high-discount sales are reducing margin.
- Regions or channels missing monthly sales targets.
- Customer segments with high average order value.
- Products with strong revenue but weak margin.
