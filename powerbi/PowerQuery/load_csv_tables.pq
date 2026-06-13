// Create a Power Query parameter named RootFolderPath first.
// Example value: C:\Users\YourName\Documents\microsoft-powerbi-retail-analytics

let
    LoadCsv = (relativePath as text, columnTypes as list) as table =>
        let
            Source = Csv.Document(
                File.Contents(RootFolderPath & relativePath),
                [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
            ),
            PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
            ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, columnTypes)
        in
            ChangedTypes
in
    LoadCsv

// Query: Fact Sales
// = LoadCsv(
//     "\data\raw\fact_sales.csv",
//     {
//         {"order_id", type text}, {"line_id", type text}, {"order_date", type date},
//         {"product_id", type text}, {"customer_id", type text}, {"store_id", type text},
//         {"quantity", Int64.Type}, {"unit_price", type number}, {"discount_rate", type number},
//         {"gross_sales", type number}, {"discount_amount", type number}, {"net_sales", type number},
//         {"unit_cost", type number}, {"cogs", type number}, {"profit", type number},
//         {"order_priority", type text}, {"payment_method", type text}
//     }
// )

// Query: Dim Product
// = LoadCsv(
//     "\data\raw\dim_product.csv",
//     {
//         {"product_id", type text}, {"product_name", type text}, {"category", type text},
//         {"subcategory", type text}, {"list_price", type number}, {"unit_cost", type number}
//     }
// )

// Query: Dim Customer
// = LoadCsv(
//     "\data\raw\dim_customer.csv",
//     {
//         {"customer_id", type text}, {"customer_name", type text}, {"segment", type text},
//         {"industry", type text}, {"region", type text}, {"signup_date", type date}
//     }
// )

// Query: Dim Store
// = LoadCsv(
//     "\data\raw\dim_store.csv",
//     {
//         {"store_id", type text}, {"store_name", type text}, {"channel", type text},
//         {"city", type text}, {"country", type text}, {"region", type text}
//     }
// )

// Query: Dim Calendar
// = LoadCsv(
//     "\data\raw\dim_calendar.csv",
//     {
//         {"date", type date}, {"year", Int64.Type}, {"quarter", type text},
//         {"month_number", Int64.Type}, {"month_name", type text}, {"year_month", type text},
//         {"day_name", type text}, {"is_weekend", type logical}
//     }
// )

// Query: Fact Targets
// = LoadCsv(
//     "\data\raw\fact_targets.csv",
//     {
//         {"year_month", type text}, {"category", type text}, {"region", type text},
//         {"sales_target", type number}, {"profit_target", type number}
//     }
// )

