# Retail data model

[Project overview](../README.md) · [DAX measures](dax.md) · [Power Query](power-query.md)

The [Excel source](../data/Sales_Performance.xlsx) contains three named tables. Each row in **SalesData** records one product line within an order. An order can span multiple lines and product categories, so adding the category order counts would count some orders more than once.

## Relationships

```mermaid
flowchart TD
    C["CustomerData · 480 customers"] -->|"CustomerID · 1 to many"| S["SalesData · 9,600 order lines"]
    P["ProductData · 60 products"] -->|"ProductID · 1 to many"| S
    D["DimDate · 1,461 days"] -->|"Date to OrderDate · 1 to many"| S
```

All three relationships are active. Filters flow from each dimension to SalesData. The separate **ForecastData** table contains the three monthly estimates saved for this version of the report. It has no relationship to the sales lines.

## Tables and fields

| CSV | Origin | Contents |
| --- | --- | --- |
| [SalesData](../data/csv/SalesData.csv) | Orders sheet | 9,600 rows with LineID as the primary key. OrderID groups lines. OrderDate, CustomerID and ProductID link the dimensions. Channel is Online, Store or Direct. |
| [CustomerData](../data/csv/CustomerData.csv) | Customers sheet | CustomerID, fictional CustomerName, Segment, Region, State and City for each of 480 customers. Region is the assigned sales territory. |
| [ProductData](../data/csv/ProductData.csv) | Products sheet | ProductID, ProductName, Category and Subcategory for 60 products across three categories. |
| [DimDate](../data/csv/DimDate.csv) | Calculated with DAX | One row per day from 1 January 2023 to 31 December 2026. Date, Year, MonthNo and MonthStart support comparisons and monthly grouping. |
| [ForecastData](../data/csv/ForecastData.csv) | DAX snapshot | MonthOrder sorts Month. ForecastValue, LowerBound and UpperBound are stored in rupees. |

The report imports the **Excel tables**. The CSV files are portable copies for review. The first three mirror workbook data, while the last two are exports of calculated tables. Importing both formats into the same model would duplicate the data. Dates in the CSVs use YYYY-MM-DD.

### Sales line calculations

| Field | Definition |
| --- | --- |
| Quantity | Units sold on the line |
| UnitPrice | Selling price per unit before discount, in INR |
| Discount | Fraction of the selling price, so 0.20 means 20% |
| UnitCost | Cost of one unit in INR |
| Sales | Quantity × UnitPrice × (1 − Discount) |
| Profit | Sales − (Quantity × UnitCost) |
| DiscountBand | Added in Power Query. Zero is **No discount**, a positive value below 0.20 is **Under 20%**, and 0.20 or higher is **20% or more**. |

The Overview sheet in Excel is a guide. Sales, profit and quantity are additive. Margin is calculated from total profit divided by total sales. Distinct order and customer counts depend on the selected group.

## Comparing years

Actual orders run from 1 January 2023 to 30 November 2026. Restricting **MonthNo** to 1–11 in the annual comparison keeps each year on the same basis. The overview includes December transactions from 2023, 2024 and 2025.

| January–November | Sales | Growth vs prior year |
| --- | ---: | ---: |
| 2023 | ₹7,556,791.05 | — |
| 2024 | ₹8,162,626.40 | 8.02% |
| 2025 | ₹9,534,349.85 | 16.80% |
| 2026 | ₹11,223,125.00 | 17.71% |

## Forecast assumptions

Power BI’s monthly line chart uses a three-month horizon, 12-month seasonality, zero ignored observations and a 95% confidence level. Its final observed month is November 2026. The second table on the Forecast page reads a fixed DAX table.

| Forecast month | Point estimate | Lower bound | Upper bound |
| --- | ---: | ---: | ---: |
| December 2026 | ₹1,213,418.97 | ₹934,333.94 | ₹1,558,188.16 |
| January 2027 | ₹829,619.51 | ₹641,385.84 | ₹1,061,057.71 |
| February 2027 | ₹878,115.20 | ₹678,878.27 | ₹1,123,082.21 |

The point estimates sum to ₹2,921,153.68. The monthly bounds apply to individual months. No combined 95% range is reported. To update the snapshot after adding actuals, review the chart, replace the three stored estimates and ranges, and regenerate the corresponding CSV. A future evaluation could compare each month’s forecast with its observed sales and report mean absolute error in INR.
