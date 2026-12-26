"""Check the published CSV snapshot offline using only the Python standard library."""
import csv
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

CSV_DIR = Path(__file__).resolve().parent / "csv"


def load(name):
    with (CSV_DIR / f"{name}.csv").open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def rounded(amount):
    return amount.quantize(D("0.01"), rounding=ROUND_HALF_UP)


def check(label, actual, expected):
    if actual != expected:
        raise ValueError(f"{label}: expected {expected}, got {actual}")


def indexed(name, key, size):
    rows = load(name)
    check(name + " row count", len(rows), size)
    index = {row[key]: row for row in rows}
    check(name + " unique keys", len(index), size)
    if "" in index:
        raise ValueError(f"Blank {key} in {name}")
    return index


def main():
    lines = indexed("SalesData", "LineID", 9600)
    products = indexed("ProductData", "ProductID", 60)
    customers = indexed("CustomerData", "CustomerID", 480)
    dates = indexed("DimDate", "Date", 1461)
    forecast = indexed("ForecastData", "Month", 3)
    for day, fields in dates.items():
        value = date.fromisoformat(day)
        check("Month start", fields["MonthStart"], value.replace(day=1).isoformat())
        check("Month number", int(fields["MonthNo"]), value.month)
        check("Calendar year", int(fields["Year"]), value.year)

    orders, active, east_orders = set(), set(), set()
    sales, profit, east_sales, tables_profit = D(0), D(0), D(0), D(0)
    units = 0
    losses = Counter()
    year_sales, monthly_sales = defaultdict(D), defaultdict(D)
    region_profit, region_sales = defaultdict(D), defaultdict(D)
    category_sales = defaultdict(D)
    for line_id, row in lines.items():
        order = row["OrderID"]
        day = date.fromisoformat(row["OrderDate"])
        if day.isoformat() not in dates:
            raise ValueError(f"Missing calendar day for {line_id}")
        region = customers[row["CustomerID"]]["Region"]
        product = products[row["ProductID"]]
        qty = int(row["Quantity"])
        discount = D(row["Discount"])
        amount = D(row["Sales"])
        gain = D(row["Profit"])
        check(line_id + " sales", amount, rounded(qty * D(row["UnitPrice"]) * (1 - discount)))
        check(line_id + " profit", gain, amount - qty * D(row["UnitCost"]))
        orders.add(order)
        active.add(row["CustomerID"])
        sales += amount
        profit += gain
        units += qty
        monthly_sales[day.strftime("%Y-%m")] += amount
        region_profit[region] += gain
        region_sales[region] += amount
        category_sales[product["Category"]] += amount
        if day.month <= 11:
            year_sales[day.year] += amount
        if day.year == 2026 and region == "East":
            east_orders.add(order)
            east_sales += amount
        if product["Subcategory"] == "Tables":
            tables_profit += gain
        if gain < 0:
            losses["20%+" if discount >= D("0.20") else "below 20%"] += 1

    check("Sales", sales, D("39253477.65"))
    check("Gross profit", profit, D("7880419.65"))
    check("Gross margin (%)", rounded(100 * profit / sales), D("20.08"))
    check("Distinct orders", len(orders), 6000)
    check("Active customers", len(active), 480)
    check("Units", units, 26420)
    check("Average order value", rounded(sales / len(orders)), D("6542.25"))
    check("East 2026", (east_sales, len(east_orders)), (D("2546328.60"), 351))
    check("Sales leader", max(region_sales, key=region_sales.get), "West")
    check("Profit leader", max(region_profit, key=region_profit.get), "South")
    check("Peak month", max(monthly_sales, key=monthly_sales.get), "2026-10")
    check("Technology share (%)", rounded(100 * category_sales["Technology"] / sales), D("58.29"))
    check("Tables gross profit", tables_profit, D("-40708.60"))
    check("Loss lines", (sum(losses.values()), losses["20%+"]), (373, 358))

    print(f"Sales INR {sales:,.2f} | Gross profit INR {profit:,.2f} | Margin {100*profit/sales:.2f}%")
    print(f"Orders {len(orders):,} | Customers {len(active)} | Units {units:,}")
    print(f"East in 2026: INR {east_sales:,.2f} from {len(east_orders)} orders")
    for year, expected in [(2024, "8.02"), (2025, "16.80"), (2026, "17.71")]:
        growth = rounded(100 * (year_sales[year] / year_sales[year - 1] - 1))
        check(f"January-November {year} YoY (%)", growth, D(expected))
        print(f"Jan-Nov {year}: INR {year_sales[year]:,.2f} | YoY {growth}%")

    total = D(0)
    for i, month in enumerate(["Dec 2026", "Jan 2027", "Feb 2027"], 1):
        row = forecast[month]
        check("Month order", int(row["MonthOrder"]), i)
        estimate = D(row["ForecastValue"])
        if not D(row["LowerBound"]) <= estimate <= D(row["UpperBound"]):
            raise ValueError(f"Estimate outside bounds for {month}")
        total += estimate
    check("Stored forecast sum", total, D("2921153.68"))
    print(f"Three-month forecast snapshot: INR {total:,.2f}")
    print("All CSV checks passed.")


if __name__ == "__main__":
    main()
