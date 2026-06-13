from __future__ import annotations

import csv
import datetime as dt
import json
import math
import random
from collections import defaultdict
from pathlib import Path


SEED = 20260612
random.seed(SEED)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "raw"
DOCS_DIR = PROJECT_ROOT / "docs"


PRODUCTS = [
    ("P001", "Contoso Laptop 13", "Hardware", "Laptops", 1099.00, 705.00),
    ("P002", "Contoso Laptop 15", "Hardware", "Laptops", 1399.00, 890.00),
    ("P003", "Contoso Workstation Pro", "Hardware", "Desktops", 1899.00, 1210.00),
    ("P004", "Contoso Mini Desktop", "Hardware", "Desktops", 799.00, 510.00),
    ("P005", "Contoso Tablet Air", "Hardware", "Tablets", 649.00, 392.00),
    ("P006", "Contoso Tablet Pro", "Hardware", "Tablets", 929.00, 585.00),
    ("P007", "Contoso Monitor 24", "Accessories", "Monitors", 229.00, 135.00),
    ("P008", "Contoso Monitor 32", "Accessories", "Monitors", 459.00, 285.00),
    ("P009", "Contoso Docking Station", "Accessories", "Docks", 189.00, 98.00),
    ("P010", "Contoso Keyboard Mouse Kit", "Accessories", "Input", 79.00, 32.00),
    ("P011", "Contoso Headset", "Accessories", "Audio", 129.00, 58.00),
    ("P012", "Contoso Webcam HD", "Accessories", "Video", 99.00, 47.00),
    ("P013", "Productivity Suite Basic", "Software", "Productivity", 149.00, 42.00),
    ("P014", "Productivity Suite Premium", "Software", "Productivity", 249.00, 70.00),
    ("P015", "Security Suite Standard", "Software", "Security", 199.00, 64.00),
    ("P016", "Security Suite Enterprise", "Software", "Security", 399.00, 128.00),
    ("P017", "Analytics Desktop License", "Software", "Analytics", 299.00, 88.00),
    ("P018", "Analytics Team License", "Software", "Analytics", 699.00, 210.00),
    ("P019", "Cloud Backup Seat", "Cloud Services", "Backup", 16.00, 5.00),
    ("P020", "Cloud Storage 1TB", "Cloud Services", "Storage", 12.00, 4.00),
    ("P021", "Cloud Compute Starter", "Cloud Services", "Compute", 89.00, 34.00),
    ("P022", "Cloud Compute Business", "Cloud Services", "Compute", 249.00, 94.00),
    ("P023", "Collaboration Seat", "Cloud Services", "Collaboration", 18.00, 6.00),
    ("P024", "Voice Meeting Add-on", "Cloud Services", "Collaboration", 9.00, 3.00),
    ("P025", "Extended Warranty 1 Year", "Services", "Warranty", 89.00, 24.00),
    ("P026", "Extended Warranty 3 Year", "Services", "Warranty", 199.00, 54.00),
    ("P027", "Deployment Support Basic", "Services", "Implementation", 499.00, 185.00),
    ("P028", "Deployment Support Premium", "Services", "Implementation", 1299.00, 495.00),
    ("P029", "Training Workshop", "Services", "Training", 899.00, 310.00),
    ("P030", "Data Migration Package", "Services", "Implementation", 1599.00, 610.00),
]

STORES = [
    ("S001", "Contoso Online US", "Online", "Seattle", "United States", "North America"),
    ("S002", "Contoso Online UK", "Online", "London", "United Kingdom", "Europe"),
    ("S003", "Contoso Online India", "Online", "Bengaluru", "India", "APAC"),
    ("S004", "Contoso Online Brazil", "Online", "Sao Paulo", "Brazil", "LATAM"),
    ("S005", "Seattle Flagship", "Retail", "Seattle", "United States", "North America"),
    ("S006", "New York Tech Center", "Retail", "New York", "United States", "North America"),
    ("S007", "London Experience Store", "Retail", "London", "United Kingdom", "Europe"),
    ("S008", "Berlin Retail Hub", "Retail", "Berlin", "Germany", "Europe"),
    ("S009", "Bengaluru Retail Hub", "Retail", "Bengaluru", "India", "APAC"),
    ("S010", "Singapore Partner Direct", "Partner", "Singapore", "Singapore", "APAC"),
    ("S011", "Mexico City Partner", "Partner", "Mexico City", "Mexico", "LATAM"),
    ("S012", "Toronto Partner Direct", "Partner", "Toronto", "Canada", "North America"),
]

FIRST_NAMES = [
    "Aarav", "Amelia", "Benjamin", "Camila", "Deepa", "Ethan", "Fatima", "Grace",
    "Hiro", "Ishaan", "Julia", "Kai", "Leah", "Mateo", "Nora", "Olivia",
    "Priya", "Ravi", "Sofia", "Theo", "Uma", "Victor", "Yara", "Zane"
]

LAST_NAMES = [
    "Adams", "Baker", "Chen", "Das", "Evans", "Garcia", "Hughes", "Iyer",
    "Jones", "Khan", "Lopez", "Miller", "Nair", "Olsen", "Patel", "Quinn",
    "Rao", "Smith", "Turner", "Usman", "Verma", "White", "Young", "Zhang"
]

SEGMENTS = ["Consumer", "Small Business", "Enterprise", "Public Sector"]
INDUSTRIES = ["Technology", "Retail", "Healthcare", "Education", "Finance", "Manufacturing", "Government"]
REGIONS = ["North America", "Europe", "APAC", "LATAM"]


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def daterange(start: dt.date, end: dt.date):
    current = start
    while current <= end:
        yield current
        current += dt.timedelta(days=1)


def weighted_choice(items: list[str], weights: list[float]) -> str:
    return random.choices(items, weights=weights, k=1)[0]


def create_calendar() -> list[dict]:
    rows = []
    for day in daterange(dt.date(2024, 1, 1), dt.date(2025, 12, 31)):
        rows.append(
            {
                "date": day.isoformat(),
                "year": day.year,
                "quarter": f"Q{((day.month - 1) // 3) + 1}",
                "month_number": day.month,
                "month_name": day.strftime("%B"),
                "year_month": day.strftime("%Y-%m"),
                "day_name": day.strftime("%A"),
                "is_weekend": str(day.weekday() >= 5).lower(),
            }
        )
    return rows


def create_customers() -> list[dict]:
    rows = []
    for idx in range(1, 251):
        segment = weighted_choice(SEGMENTS, [0.35, 0.30, 0.25, 0.10])
        region = weighted_choice(REGIONS, [0.42, 0.25, 0.23, 0.10])
        signup = dt.date(2022, 1, 1) + dt.timedelta(days=random.randint(0, 900))
        rows.append(
            {
                "customer_id": f"C{idx:03d}",
                "customer_name": f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}",
                "segment": segment,
                "industry": random.choice(INDUSTRIES),
                "region": region,
                "signup_date": signup.isoformat(),
            }
        )
    return rows


def product_weight(product: tuple[str, str, str, str, float, float], month: int) -> float:
    category = product[2]
    base = {
        "Hardware": 1.15,
        "Accessories": 1.35,
        "Software": 1.00,
        "Cloud Services": 1.45,
        "Services": 0.80,
    }[category]
    if category == "Hardware" and month in [8, 9, 10, 11]:
        base *= 1.25
    if category in ["Cloud Services", "Software"] and month in [1, 2, 3, 10, 11, 12]:
        base *= 1.15
    if category == "Services" and month in [3, 6, 9, 12]:
        base *= 1.35
    return base


def quantity_for_category(category: str) -> int:
    if category == "Cloud Services":
        return random.randint(5, 60)
    if category == "Software":
        return random.randint(1, 18)
    if category == "Accessories":
        return random.randint(1, 8)
    if category == "Services":
        return random.randint(1, 3)
    return random.randint(1, 4)


def create_sales(customers: list[dict]) -> list[dict]:
    product_by_id = {p[0]: p for p in PRODUCTS}
    stores_by_region = defaultdict(list)
    for store in STORES:
        stores_by_region[store[5]].append(store)

    rows = []
    order_counter = 1
    line_counter = 1
    priorities = ["Standard", "Standard", "Standard", "Expedited", "Contract"]
    payment_methods = ["Card", "Invoice", "Bank Transfer", "Marketplace"]
    monthly_factor = {
        1: 0.95, 2: 0.92, 3: 1.05, 4: 0.98, 5: 1.02, 6: 1.10,
        7: 0.97, 8: 1.08, 9: 1.15, 10: 1.18, 11: 1.35, 12: 1.28,
    }

    for day in daterange(dt.date(2024, 1, 1), dt.date(2025, 12, 31)):
        weekday_factor = 0.74 if day.weekday() >= 5 else 1.0
        year_growth = 1.14 if day.year == 2025 else 1.0
        expected_orders = 7.2 * monthly_factor[day.month] * weekday_factor * year_growth
        orders_today = max(1, int(random.gauss(expected_orders, 2.4)))

        for _ in range(orders_today):
            customer = random.choice(customers)
            if random.random() < 0.70 and stores_by_region[customer["region"]]:
                store = random.choice(stores_by_region[customer["region"]])
            else:
                store = random.choice(STORES)

            order_id = f"O{day.strftime('%Y%m%d')}-{order_counter:05d}"
            order_counter += 1
            line_count = weighted_choice([1, 2, 3], [0.62, 0.28, 0.10])
            priority = random.choice(priorities)
            payment = random.choice(payment_methods)

            for _line in range(line_count):
                weights = [product_weight(product, day.month) for product in PRODUCTS]
                product_id = random.choices([p[0] for p in PRODUCTS], weights=weights, k=1)[0]
                product = product_by_id[product_id]
                category = product[2]
                list_price = product[4]
                unit_cost = product[5]
                quantity = quantity_for_category(category)

                segment_discount = {
                    "Consumer": 0.04,
                    "Small Business": 0.07,
                    "Enterprise": 0.11,
                    "Public Sector": 0.13,
                }[customer["segment"]]
                channel_discount = 0.02 if store[2] == "Online" else 0.0
                seasonal_discount = 0.04 if day.month in [11, 12] else 0.0
                random_discount = random.choice([0.00, 0.01, 0.02, 0.03, 0.05])
                discount_rate = min(0.28, segment_discount + channel_discount + seasonal_discount + random_discount)

                unit_price = round(list_price * random.uniform(0.97, 1.04), 2)
                gross_sales = round(unit_price * quantity, 2)
                discount_amount = round(gross_sales * discount_rate, 2)
                net_sales = round(gross_sales - discount_amount, 2)
                cogs = round(unit_cost * quantity, 2)
                profit = round(net_sales - cogs, 2)

                rows.append(
                    {
                        "order_id": order_id,
                        "line_id": f"L{line_counter:07d}",
                        "order_date": day.isoformat(),
                        "product_id": product_id,
                        "customer_id": customer["customer_id"],
                        "store_id": store[0],
                        "quantity": quantity,
                        "unit_price": f"{unit_price:.2f}",
                        "discount_rate": f"{discount_rate:.4f}",
                        "gross_sales": f"{gross_sales:.2f}",
                        "discount_amount": f"{discount_amount:.2f}",
                        "net_sales": f"{net_sales:.2f}",
                        "unit_cost": f"{unit_cost:.2f}",
                        "cogs": f"{cogs:.2f}",
                        "profit": f"{profit:.2f}",
                        "order_priority": priority,
                        "payment_method": payment,
                    }
                )
                line_counter += 1
    return rows


def create_targets(sales_rows: list[dict]) -> list[dict]:
    product_category = {product[0]: product[2] for product in PRODUCTS}
    store_region = {store[0]: store[5] for store in STORES}
    actuals = defaultdict(lambda: {"sales": 0.0, "profit": 0.0})

    for row in sales_rows:
        month = row["order_date"][:7]
        category = product_category[row["product_id"]]
        region = store_region[row["store_id"]]
        key = (month, category, region)
        actuals[key]["sales"] += float(row["net_sales"])
        actuals[key]["profit"] += float(row["profit"])

    targets = []
    for (month, category, region), values in sorted(actuals.items()):
        target_multiplier = random.uniform(0.94, 1.10)
        profit_multiplier = random.uniform(0.92, 1.08)
        targets.append(
            {
                "year_month": month,
                "category": category,
                "region": region,
                "sales_target": f"{values['sales'] * target_multiplier:.2f}",
                "profit_target": f"{values['profit'] * profit_multiplier:.2f}",
            }
        )
    return targets


def create_dashboard_preview(summary: dict, monthly_sales: dict[str, float], category_sales: dict[str, float]) -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    months = sorted(monthly_sales)
    max_month = max(monthly_sales.values())
    points = []
    for idx, month in enumerate(months):
        x = 70 + idx * (650 / max(1, len(months) - 1))
        y = 360 - (monthly_sales[month] / max_month) * 190
        points.append((x, y))

    categories = sorted(category_sales.items(), key=lambda item: item[1], reverse=True)
    max_category = max(category_sales.values())

    def money(value: float) -> str:
        return f"${value / 1_000_000:.2f}M"

    polyline = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    bar_svg = []
    for idx, (category, value) in enumerate(categories):
        width = 260 * (value / max_category)
        y = 510 + idx * 32
        bar_svg.append(
            f'<text x="740" y="{y + 14}" font-size="12" fill="#374151">{category}</text>'
            f'<rect x="870" y="{y}" width="{width:.1f}" height="18" rx="3" fill="#2563EB"/>'
            f'<text x="{880 + width:.1f}" y="{y + 14}" font-size="12" fill="#111827">{money(value)}</text>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="720" viewBox="0 0 1200 720">
  <rect width="1200" height="720" fill="#F8FAFC"/>
  <text x="48" y="58" font-family="Segoe UI, Arial, sans-serif" font-size="28" font-weight="700" fill="#111827">Contoso Retail Sales Analytics</text>
  <text x="48" y="86" font-family="Segoe UI, Arial, sans-serif" font-size="14" fill="#4B5563">Power BI executive overview mockup generated from the synthetic dataset</text>

  <g font-family="Segoe UI, Arial, sans-serif">
    <rect x="48" y="116" width="250" height="104" rx="8" fill="#FFFFFF" stroke="#E5E7EB"/>
    <text x="68" y="148" font-size="13" fill="#6B7280">Total Sales</text>
    <text x="68" y="188" font-size="30" font-weight="700" fill="#111827">{money(summary["total_sales"])}</text>

    <rect x="318" y="116" width="250" height="104" rx="8" fill="#FFFFFF" stroke="#E5E7EB"/>
    <text x="338" y="148" font-size="13" fill="#6B7280">Total Profit</text>
    <text x="338" y="188" font-size="30" font-weight="700" fill="#111827">{money(summary["total_profit"])}</text>

    <rect x="588" y="116" width="250" height="104" rx="8" fill="#FFFFFF" stroke="#E5E7EB"/>
    <text x="608" y="148" font-size="13" fill="#6B7280">Profit Margin</text>
    <text x="608" y="188" font-size="30" font-weight="700" fill="#111827">{summary["profit_margin"]:.1%}</text>

    <rect x="858" y="116" width="250" height="104" rx="8" fill="#FFFFFF" stroke="#E5E7EB"/>
    <text x="878" y="148" font-size="13" fill="#6B7280">Orders</text>
    <text x="878" y="188" font-size="30" font-weight="700" fill="#111827">{summary["total_orders"]:,}</text>

    <rect x="48" y="254" width="690" height="258" rx="8" fill="#FFFFFF" stroke="#E5E7EB"/>
    <text x="70" y="290" font-size="16" font-weight="700" fill="#111827">Monthly Sales Trend</text>
    <line x1="70" y1="365" x2="720" y2="365" stroke="#E5E7EB"/>
    <line x1="70" y1="300" x2="70" y2="365" stroke="#E5E7EB"/>
    <polyline points="{polyline}" fill="none" stroke="#2563EB" stroke-width="4"/>
    <circle cx="{points[-1][0]:.1f}" cy="{points[-1][1]:.1f}" r="6" fill="#059669"/>
    <text x="70" y="476" font-size="12" fill="#6B7280">2024-2025 monthly revenue with seasonal peaks in Q4</text>

    <rect x="48" y="536" width="650" height="122" rx="8" fill="#FFFFFF" stroke="#E5E7EB"/>
    <text x="70" y="572" font-size="16" font-weight="700" fill="#111827">Recommended Slicers</text>
    <text x="70" y="610" font-size="13" fill="#374151">Year</text>
    <text x="180" y="610" font-size="13" fill="#374151">Region</text>
    <text x="310" y="610" font-size="13" fill="#374151">Category</text>
    <text x="460" y="610" font-size="13" fill="#374151">Customer Segment</text>

    <rect x="718" y="254" width="430" height="404" rx="8" fill="#FFFFFF" stroke="#E5E7EB"/>
    <text x="740" y="290" font-size="16" font-weight="700" fill="#111827">Sales by Category</text>
    {"".join(bar_svg)}
  </g>
</svg>
"""
    (DOCS_DIR / "dashboard-preview.svg").write_text(svg, encoding="utf-8")


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    calendar = create_calendar()
    customers = create_customers()
    product_rows = [
        {
            "product_id": product_id,
            "product_name": product_name,
            "category": category,
            "subcategory": subcategory,
            "list_price": f"{list_price:.2f}",
            "unit_cost": f"{unit_cost:.2f}",
        }
        for product_id, product_name, category, subcategory, list_price, unit_cost in PRODUCTS
    ]
    store_rows = [
        {
            "store_id": store_id,
            "store_name": store_name,
            "channel": channel,
            "city": city,
            "country": country,
            "region": region,
        }
        for store_id, store_name, channel, city, country, region in STORES
    ]
    sales = create_sales(customers)
    targets = create_targets(sales)

    write_csv(
        DATA_DIR / "dim_calendar.csv",
        calendar,
        ["date", "year", "quarter", "month_number", "month_name", "year_month", "day_name", "is_weekend"],
    )
    write_csv(
        DATA_DIR / "dim_product.csv",
        product_rows,
        ["product_id", "product_name", "category", "subcategory", "list_price", "unit_cost"],
    )
    write_csv(
        DATA_DIR / "dim_customer.csv",
        customers,
        ["customer_id", "customer_name", "segment", "industry", "region", "signup_date"],
    )
    write_csv(
        DATA_DIR / "dim_store.csv",
        store_rows,
        ["store_id", "store_name", "channel", "city", "country", "region"],
    )
    write_csv(
        DATA_DIR / "fact_sales.csv",
        sales,
        [
            "order_id", "line_id", "order_date", "product_id", "customer_id", "store_id",
            "quantity", "unit_price", "discount_rate", "gross_sales", "discount_amount",
            "net_sales", "unit_cost", "cogs", "profit", "order_priority", "payment_method",
        ],
    )
    write_csv(
        DATA_DIR / "fact_targets.csv",
        targets,
        ["year_month", "category", "region", "sales_target", "profit_target"],
    )

    total_sales = sum(float(row["net_sales"]) for row in sales)
    total_profit = sum(float(row["profit"]) for row in sales)
    total_orders = len({row["order_id"] for row in sales})
    units_sold = sum(int(row["quantity"]) for row in sales)
    monthly_sales = defaultdict(float)
    category_sales = defaultdict(float)
    product_category = {product[0]: product[2] for product in PRODUCTS}
    for row in sales:
        monthly_sales[row["order_date"][:7]] += float(row["net_sales"])
        category_sales[product_category[row["product_id"]]] += float(row["net_sales"])

    summary = {
        "seed": SEED,
        "date_range": "2024-01-01 to 2025-12-31",
        "sales_rows": len(sales),
        "total_orders": total_orders,
        "products": len(product_rows),
        "customers": len(customers),
        "stores": len(store_rows),
        "target_rows": len(targets),
        "total_sales": round(total_sales, 2),
        "total_profit": round(total_profit, 2),
        "profit_margin": round(total_profit / total_sales, 4),
        "units_sold": units_sold,
        "average_order_value": round(total_sales / total_orders, 2),
    }

    (DOCS_DIR / "generated-metrics.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    create_dashboard_preview(summary, monthly_sales, category_sales)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

