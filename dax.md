# DAX reference

[Project overview](../README.md) · [Data model](model.md)

These are the 12 measures and two calculated tables in the submitted report. Each code block is a separate definition. For the source fields and discount bands, see the [Power Query transformations](power-query.md).

## Measures

### Total Sales

Home table **SalesData**. Sales already include discounts. Applying the discount again would understate revenue.

```dax
Total Sales =
SUM(SalesData[Sales])
```

### Total Profit

Home table **SalesData**. Gross profit deducts the cost of the items sold. The dataset excludes overheads and tax.

```dax
Total Profit =
SUM(SalesData[Profit])
```

### Profit Margin

Home table **SalesData**. Calculate a ratio of totals so that the result is weighted by sales. Format as a percentage.

```dax
Profit Margin =
DIVIDE([Total Profit], [Total Sales])
```

### Total Orders

Home table **SalesData**. An order can have several lines. Count distinct orders again for each filter selection.

```dax
Total Orders =
DISTINCTCOUNT(SalesData[OrderID])
```

### Units Sold

Home table **SalesData**. A single order line may represent several units.

```dax
Units Sold =
SUM(SalesData[Quantity])
```

### Active Customers

Home table **SalesData**. Counts customers who placed at least one order in the selection.

```dax
Active Customers =
DISTINCTCOUNT(SalesData[CustomerID])
```

### Average Order Value

Home table **SalesData**. With all filters cleared this is ₹6,542.25 per distinct order.

```dax
Average Order Value =
DIVIDE([Total Sales], [Total Orders])
```

### Loss Lines

Home table **SalesData**. Counts individual order lines with negative profit. The addition returns zero when no lines qualify.

```dax
Loss Lines =
COUNTROWS(FILTER(SalesData, SalesData[Profit] < 0)) + 0
```

### Sales PY

Home table **SalesData**. Shifts the selected dates back one year. The annual comparison on Forecast applies MonthNo ≤ 11.

```dax
Sales PY =
CALCULATE(
    [Total Sales],
    SAMEPERIODLASTYEAR(DimDate[Date])
)
```

### Sales YoY %

Home table **SalesData**. Format the result as a percentage. The first year has no matching prior period, so its growth is blank.

```dax
Sales YoY % =
DIVIDE(
    [Total Sales] - [Sales PY],
    [Sales PY]
)
```

### Forecast

Home table **ForecastData**. Totals the three stored point estimates. This measure reads the snapshot below.

```dax
Forecast =
SUM(ForecastData[ForecastValue])
```

### 95% Range

Home table **ForecastData**. Displays a monthly range as text. It intentionally leaves the total row blank because adding the bounds would not give a valid 95% interval for the combined period.

```dax
95% Range =
VAR LowerValue =
    MAX(ForecastData[LowerBound])

VAR UpperValue =
    MAX(ForecastData[UpperBound])

RETURN
IF(
    ISINSCOPE(ForecastData[Month]),
    "₹" &
    FORMAT(LowerValue / 1000000, "0.00") &
    "M – ₹" &
    FORMAT(UpperValue / 1000000, "0.00") &
    "M",
    BLANK()
)
```

## Calculated tables

### DimDate

```dax
DimDate =
ADDCOLUMNS(
 CALENDAR(
 DATE(YEAR(MIN(SalesData[OrderDate])), 1, 1),
 DATE(YEAR(MAX(SalesData[OrderDate])), 12, 31)
 ),
 "Year", YEAR([Date]),
 "MonthNo", MONTH([Date]),
 "MonthStart", DATE(YEAR([Date]), MONTH([Date]), 1)
)
```

### ForecastData

```dax
ForecastData =
DATATABLE(
    "MonthOrder", INTEGER,
    "Month", STRING,
    "ForecastValue", DOUBLE,
    "LowerBound", DOUBLE,
    "UpperBound", DOUBLE,
    {
        {1, "Dec 2026", 1213418.97, 934333.94, 1558188.16},
        {2, "Jan 2027", 829619.51, 641385.84, 1061057.71},
        {3, "Feb 2027", 878115.20, 678878.27, 1123082.21}
    }
)
```
