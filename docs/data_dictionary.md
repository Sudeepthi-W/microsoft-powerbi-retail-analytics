# Data Dictionary

## Fact Sales

| Column | Description |
| --- | --- |
| `order_id` | Unique order identifier. |
| `line_id` | Unique order line identifier. |
| `order_date` | Date of the sale. |
| `product_id` | Product key. |
| `customer_id` | Customer key. |
| `store_id` | Store or channel key. |
| `quantity` | Units sold. |
| `unit_price` | Selling price before discount. |
| `discount_rate` | Discount percentage applied to the line. |
| `gross_sales` | Quantity multiplied by unit price. |
| `discount_amount` | Discount amount. |
| `net_sales` | Gross sales less discount. |
| `unit_cost` | Cost per unit. |
| `cogs` | Cost of goods sold. |
| `profit` | Net sales less cost of goods sold. |
| `order_priority` | Standard, expedited, or contract order. |
| `payment_method` | Payment method category. |

## Dim Product

| Column | Description |
| --- | --- |
| `product_id` | Product key. |
| `product_name` | Product name. |
| `category` | Product category. |
| `subcategory` | Product subcategory. |
| `list_price` | Standard list price. |
| `unit_cost` | Standard unit cost. |

## Dim Customer

| Column | Description |
| --- | --- |
| `customer_id` | Customer key. |
| `customer_name` | Synthetic customer name. |
| `segment` | Customer segment. |
| `industry` | Industry grouping. |
| `region` | Customer region. |
| `signup_date` | Customer signup date. |

## Dim Store

| Column | Description |
| --- | --- |
| `store_id` | Store key. |
| `store_name` | Store or channel location name. |
| `channel` | Online, retail, or partner. |
| `city` | Store city. |
| `country` | Store country. |
| `region` | Sales region. |

## Dim Calendar

| Column | Description |
| --- | --- |
| `date` | Calendar date. |
| `year` | Calendar year. |
| `quarter` | Calendar quarter label. |
| `month_number` | Month number. |
| `month_name` | Month name. |
| `year_month` | YYYY-MM period key. |
| `day_name` | Day name. |
| `is_weekend` | Weekend flag. |

## Fact Targets

| Column | Description |
| --- | --- |
| `year_month` | Target month. |
| `category` | Target category. |
| `region` | Target region. |
| `sales_target` | Monthly sales target. |
| `profit_target` | Monthly profit target. |

