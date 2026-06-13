-- SQL Server compatible schema for the synthetic retail analytics dataset.

CREATE TABLE dbo.DimCalendar (
    [date] date NOT NULL PRIMARY KEY,
    [year] int NOT NULL,
    quarter varchar(2) NOT NULL,
    month_number int NOT NULL,
    month_name varchar(20) NOT NULL,
    year_month char(7) NOT NULL,
    day_name varchar(20) NOT NULL,
    is_weekend bit NOT NULL
);

CREATE TABLE dbo.DimProduct (
    product_id varchar(10) NOT NULL PRIMARY KEY,
    product_name varchar(100) NOT NULL,
    category varchar(50) NOT NULL,
    subcategory varchar(50) NOT NULL,
    list_price decimal(12, 2) NOT NULL,
    unit_cost decimal(12, 2) NOT NULL
);

CREATE TABLE dbo.DimCustomer (
    customer_id varchar(10) NOT NULL PRIMARY KEY,
    customer_name varchar(100) NOT NULL,
    segment varchar(50) NOT NULL,
    industry varchar(50) NOT NULL,
    region varchar(50) NOT NULL,
    signup_date date NOT NULL
);

CREATE TABLE dbo.DimStore (
    store_id varchar(10) NOT NULL PRIMARY KEY,
    store_name varchar(100) NOT NULL,
    channel varchar(50) NOT NULL,
    city varchar(50) NOT NULL,
    country varchar(50) NOT NULL,
    region varchar(50) NOT NULL
);

CREATE TABLE dbo.FactSales (
    order_id varchar(20) NOT NULL,
    line_id varchar(30) NOT NULL PRIMARY KEY,
    order_date date NOT NULL,
    product_id varchar(10) NOT NULL,
    customer_id varchar(10) NOT NULL,
    store_id varchar(10) NOT NULL,
    quantity int NOT NULL,
    unit_price decimal(12, 2) NOT NULL,
    discount_rate decimal(6, 4) NOT NULL,
    gross_sales decimal(12, 2) NOT NULL,
    discount_amount decimal(12, 2) NOT NULL,
    net_sales decimal(12, 2) NOT NULL,
    unit_cost decimal(12, 2) NOT NULL,
    cogs decimal(12, 2) NOT NULL,
    profit decimal(12, 2) NOT NULL,
    order_priority varchar(20) NOT NULL,
    payment_method varchar(30) NOT NULL,
    CONSTRAINT FK_FactSales_DimCalendar FOREIGN KEY (order_date) REFERENCES dbo.DimCalendar([date]),
    CONSTRAINT FK_FactSales_DimProduct FOREIGN KEY (product_id) REFERENCES dbo.DimProduct(product_id),
    CONSTRAINT FK_FactSales_DimCustomer FOREIGN KEY (customer_id) REFERENCES dbo.DimCustomer(customer_id),
    CONSTRAINT FK_FactSales_DimStore FOREIGN KEY (store_id) REFERENCES dbo.DimStore(store_id)
);

CREATE TABLE dbo.FactTargets (
    year_month char(7) NOT NULL,
    category varchar(50) NOT NULL,
    region varchar(50) NOT NULL,
    sales_target decimal(12, 2) NOT NULL,
    profit_target decimal(12, 2) NOT NULL,
    CONSTRAINT PK_FactTargets PRIMARY KEY (year_month, category, region)
);

