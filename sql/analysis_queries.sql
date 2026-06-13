-- SQL Server analysis queries that mirror the Power BI business questions.

-- 1. Executive KPI summary
SELECT
    SUM(net_sales) AS total_sales,
    SUM(profit) AS total_profit,
    SUM(profit) / NULLIF(SUM(net_sales), 0) AS profit_margin,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS units_sold,
    SUM(net_sales) / NULLIF(COUNT(DISTINCT order_id), 0) AS average_order_value
FROM dbo.FactSales;

-- 2. Monthly sales and profit trend
SELECT
    c.year_month,
    SUM(s.net_sales) AS total_sales,
    SUM(s.profit) AS total_profit,
    SUM(s.profit) / NULLIF(SUM(s.net_sales), 0) AS profit_margin
FROM dbo.FactSales AS s
JOIN dbo.DimCalendar AS c
    ON s.order_date = c.[date]
GROUP BY c.year_month
ORDER BY c.year_month;

-- 3. Category performance
SELECT
    p.category,
    SUM(s.quantity) AS units_sold,
    SUM(s.net_sales) AS total_sales,
    SUM(s.profit) AS total_profit,
    SUM(s.profit) / NULLIF(SUM(s.net_sales), 0) AS profit_margin
FROM dbo.FactSales AS s
JOIN dbo.DimProduct AS p
    ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY total_sales DESC;

-- 4. Store and channel performance
SELECT
    st.region,
    st.channel,
    st.store_name,
    COUNT(DISTINCT s.order_id) AS total_orders,
    SUM(s.net_sales) AS total_sales,
    SUM(s.profit) AS total_profit,
    SUM(s.profit) / NULLIF(SUM(s.net_sales), 0) AS profit_margin
FROM dbo.FactSales AS s
JOIN dbo.DimStore AS st
    ON s.store_id = st.store_id
GROUP BY st.region, st.channel, st.store_name
ORDER BY total_sales DESC;

-- 5. Target attainment by month and category
WITH sales_by_month_category AS (
    SELECT
        c.year_month,
        p.category,
        st.region,
        SUM(s.net_sales) AS total_sales,
        SUM(s.profit) AS total_profit
    FROM dbo.FactSales AS s
    JOIN dbo.DimCalendar AS c
        ON s.order_date = c.[date]
    JOIN dbo.DimProduct AS p
        ON s.product_id = p.product_id
    JOIN dbo.DimStore AS st
        ON s.store_id = st.store_id
    GROUP BY c.year_month, p.category, st.region
)
SELECT
    a.year_month,
    a.category,
    a.region,
    a.total_sales,
    t.sales_target,
    a.total_sales - t.sales_target AS sales_target_variance,
    a.total_sales / NULLIF(t.sales_target, 0) AS sales_target_attainment,
    a.total_profit,
    t.profit_target,
    a.total_profit - t.profit_target AS profit_target_variance
FROM sales_by_month_category AS a
JOIN dbo.FactTargets AS t
    ON a.year_month = t.year_month
    AND a.category = t.category
    AND a.region = t.region
ORDER BY a.year_month, a.category, a.region;

-- 6. Customer segment analysis
SELECT
    c.segment,
    c.industry,
    COUNT(DISTINCT c.customer_id) AS active_customers,
    COUNT(DISTINCT s.order_id) AS total_orders,
    SUM(s.net_sales) AS total_sales,
    SUM(s.net_sales) / NULLIF(COUNT(DISTINCT s.order_id), 0) AS average_order_value
FROM dbo.FactSales AS s
JOIN dbo.DimCustomer AS c
    ON s.customer_id = c.customer_id
GROUP BY c.segment, c.industry
ORDER BY total_sales DESC;

