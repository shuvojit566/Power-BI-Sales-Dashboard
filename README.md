# Sales Performance Dashboard with Power BI and Gemini

**[Samit Kumar Desmukh](https://github.com/samitdesmukh)** · Retail analytics · January 2023 – November 2026 · India

[Power BI report](Sales_Performance_Dashboard_Samit_Desmukh.pbix) · [Explore the dataset](Sales_Performance.xlsx) · [View all screenshots](screenshots) · [Try the assistant](AI_Sales_Assistant.pbiviz)

**Sales grew by 17.71% in the first eleven months of 2026. Did profitability keep pace?** Gross profit rose by 13.82% over the same period, while gross margin fell from 20.35% to 19.67%. The difference matters for a retailer deciding which products to promote and how much to discount.

I built this four-page Power BI report to investigate those decisions using 6,000 simulated retail orders. A sales manager can compare regions, a category manager can trace losses to individual product groups, and a planning team can review a three-month sales forecast. The final page lets users ask questions in plain English about the data they have selected.


## Project overview

The dataset covers **47 months of recorded sales** across four regions, three sales channels and three customer segments. All customers and transactions are fictional. The monetary values are in Indian rupees (INR). With filters cleared, the report shows the following results for recorded sales only.

| Key performance indicator | Result | How to read it |
| --- | ---: | --- |
| Total sales | ₹39,253,477.65 | Revenue after discounts |
| Gross profit | ₹7,880,419.65 | Sales less the cost of the units sold, before overheads and tax |
| Profit margin | 20.08% | Gross profit as a share of sales |
| Total orders | 6,000 | Distinct order IDs across 9,600 order lines |
| Units sold | 26,420 | Sum of the quantities across all lines |
| Active customers | 480 | Customers who placed at least one order |
| Average order value | ₹6,542.25 | Sales divided by the number of distinct orders |

### Start here

- **For a quick review**, follow the [dashboard walkthrough](#dashboard-walkthrough) below. Each section includes a business question, a screenshot and a finding to check.
- **For an interactive review**, [open the report in Power BI Desktop](#run-the-project). The saved report and Local chat mode work without a Gemini API key.
- **For a technical review**, inspect the [data model](model.md), [Power Query transformations](power-query.md), [DAX definitions](dax.md) and [custom visual source](AI_Sales_Assistant.pbiviz).

## Dashboard walkthrough

[Overview](#1-overview) · [Customers and products](#2-customers-and-products) · [Sales forecast](#3-sales-forecast) · [AI Sales Assistant](#4-ai-sales-assistant)

### 1. Overview

**Which region leads on sales, and which earns the most gross profit?**

The opening dashboard combines five KPI cards with a monthly sales chart, a category breakdown and a regional table. The **Year**, **Region**, **Category** and **Channel** slicers let the reader examine the same measures for different parts of the business.

| Region | Sales | Gross profit | Margin |
| --- | ---: | ---: | ---: |
| West | ₹10,792,920.00 | ₹1,991,202.00 | 18.45% |
| South | ₹10,584,947.45 | ₹2,143,510.45 | 20.25% |
| North | ₹8,968,197.05 | ₹1,882,253.05 | 20.99% |
| East | ₹8,907,413.15 | ₹1,863,454.15 | 20.92% |

West sold **₹207,972.55 more** than South, yet South earned **₹152,308.45 more gross profit**. North had the highest margin at 20.99%. Across all regions, Technology was the largest category with 58.29% of sales. Online orders accounted for 50.98% of sales.

**Try it in the report.** Clear all filters and select **Furniture** under Category. Compare West and South in the regional table. South earned ₹444,435.35 in furniture profit against ₹346,173.15 in West. That ₹98,262.20 difference accounts for approximately 65% of the overall profit gap between the two regions. Furniture is a useful starting point for reviewing pricing and product mix.

### Sales Performance Overview Dashboard
<img width="1366" height="728" alt="Sales_Performance_Dashboard_Overview" src="https://github.com/user-attachments/assets/b9c4cad1-09a5-4071-b2bb-017a4a9630e4" />


### 2. Customers and Products

**Who places larger orders, and where do sales turn into losses?**

The **Customer Segment** selector switches between Consumer, Corporate and Home Office buyers. The bar chart ranks the ten highest-spending customers in the selection. The product matrix lets the reader expand a category into subcategories and compare sales, profit, margin and loss-making lines.

| Segment | Customers | Orders | Sales | Average order value |
| --- | ---: | ---: | ---: | ---: |
| Consumer | 245 | 2,630 | ₹15,134,929.45 | ₹5,754.73 |
| Corporate | 130 | 2,086 | ₹16,050,055.30 | ₹7,694.18 |
| Home Office | 105 | 1,284 | ₹8,068,492.90 | ₹6,283.87 |

Consumer buyers placed the most orders. Corporate buyers placed 544 fewer orders, yet generated more sales. Their average order was ₹1,939.45 larger. Select these two segments in turn to see how the customer count and average order value change.

#### A closer look at discounting

A **loss line** is one product line with negative gross profit. Other items in the same order may still earn a profit.

| Discount on the line | Order lines | Loss lines | Gross margin |
| --- | ---: | ---: | ---: |
| No discount | 1,781 | 0 | 29.65% |
| Above 0% and below 20% | 5,806 | 15 | 21.77% |
| 20% or more | 2,013 | 358 | 4.48% |

Discounts of at least 20% appeared on **358 of the 373 loss lines (95.98%)**. Within that discount band, 17.78% of lines lost money. The first percentage describes where losses were concentrated. The second shows how frequently a deeply discounted line lost money.

**Try it in the report.** Expand **Furniture → Tables** in the product matrix. Tables generated ₹3,117,508.40 in sales and a gross loss of ₹40,708.60. The [underlying sales lines](csv/SalesData.csv) show that table sales with discounts of 20% or more lost ₹145,867.60, outweighing the ₹105,159.00 earned on the remaining table sales.

A practical next step is to test a minimum margin for table promotions and track both units sold and gross profit. The observed relationship alone cannot establish how customers would respond to a different price.

### Customers and Products Analysis Dashboard
<img width="1363" height="728" alt="Customers and Products" src="https://github.com/user-attachments/assets/d348f4e2-fb33-400a-b605-0775f15f9995" />



### 3. Sales Forecast

**How much did sales grow over comparable months, and what do the next three months look like?**

The last recorded sale was on 30 November 2026. Comparing 2026 with a full twelve months of 2025 would give the earlier year an extra month. The annual comparison therefore applies `DimDate[MonthNo] ≤ 11` to every year. The Overview page still includes December sales from 2023 through 2025.

The table below adds gross profit and margin from the sales lines to the report’s matching-month comparison.

| January–November | Sales | Sales growth | Gross profit | Gross margin |
| --- | ---: | ---: | ---: | ---: |
| 2023 | ₹7,556,791.05 | — | ₹1,516,893.05 | 20.07% |
| 2024 | ₹8,162,626.40 | 8.02% | ₹1,644,646.40 | 20.15% |
| 2025 | ₹9,534,349.85 | 16.80% | ₹1,939,964.85 | 20.35% |
| 2026 | ₹11,223,125.00 | 17.71% | ₹2,208,117.00 | 19.67% |

Two changes explain the higher sales in 2026. Order volume rose from **1,473 to 1,623**, and average order value rose from **₹6,472.74 to ₹6,915.05**. Gross profit grew more slowly than sales during the same eleven months. Reviewing the mix of products and discounts can help identify where margin narrowed.

#### Three-month outlook

The Power BI line chart uses monthly sales, a 12-month seasonal period, a three-month forecast horizon and a 95% confidence level. The shaded area shows the range around each monthly estimate.

| Month | Projected sales | Monthly 95% range |
| --- | ---: | ---: |
| December 2026 | ₹1,213,418.97 | ₹934,333.94 – ₹1,558,188.16 |
| January 2027 | ₹829,619.51 | ₹641,385.84 – ₹1,061,057.71 |
| February 2027 | ₹878,115.20 | ₹678,878.27 – ₹1,123,082.21 |
| **Three-month total** | **₹2,921,153.68** | — |

The line chart generates the forecast. The adjacent table reads a [saved snapshot](data/csv/ForecastData.csv) stored in DAX. Refreshing Excel leaves the snapshot unchanged. The monthly bounds apply to individual months, so the report leaves the combined range blank. Forecast accuracy remains untested until actual sales for these months are available.

### Sales Forecast Dashboard
<img width="1366" height="731" alt="Sales_Forecast" src="https://github.com/user-attachments/assets/394276e3-3e50-4328-82d8-54cd76d4f1a7" />


### 4. AI Sales Assistant

**Can a user check a business question without writing a DAX query?**

The custom visual receives sales, gross profit and units sold grouped by month, region, category, subcategory, channel and customer segment. It calculates margins and matching-month growth from the selected data. Changing the selection resets the conversation so earlier answers do not carry over to a different set of figures.

| Mode | How it works | What you need |
| --- | --- | --- |
| **Local** | TypeScript calculates answers to supported questions inside the visual. | The report with its embedded visual |
| **Gemini** | A local Python helper sends the question and filtered summaries to Gemini for an explanation and follow-up discussion. | Python 3.10+, internet access and your own Gemini API key |

**Try these questions in Local mode.** Start with the filters cleared, then apply the selections shown in the final row.

| Question | Expected result |
| --- | --- |
| Which region earned the most profit? | South, ₹2,143,510.45 |
| Which category led in sales? | Technology, ₹22,879,507.35 in sales |
| Which subcategories made a loss? | Tables, a gross loss of ₹40,708.60 |
| With **2026** and **East** selected, ask *What are total sales?* | ₹2,546,328.60 |

The assistant has access to grouped sales figures. Use the other pages for individual customers, distinct order counts and forecast values. Check important AI-generated explanations against the report before acting on them.

### AI Sales Assistant Dashboard
<img width="1366" height="729" alt="AI_Sales_Assistant" src="https://github.com/user-attachments/assets/e7a0fa9a-a98e-4d53-aae0-554ade8067c7" />


## How the report was built

### Data preparation and modelling

I used the [Excel workbook](Sales_Performance.xlsx) as the source for three named tables. Power Query assigns the date, quantity, currency and percentage types and groups discounts into the three bands used in the report. The workbook already includes discounts in the Sales column.

The model uses a **star schema**. The customer, product and date tables each filter the central sales table through an active one-to-many relationship.

```mermaid
flowchart TD
    C["CustomerData · 480 customers"] -->|"CustomerID"| S["SalesData · 9,600 order lines"]
    P["ProductData · 60 products"] -->|"ProductID"| S
    D["DimDate · 1,461 dates"] -->|"Date to OrderDate"| S
```

DAX creates the calendar and the separate three-row forecast table. Keeping forecast estimates separate prevents them from entering historical sales totals. The [data dictionary](model.md) documents each table, and the [five CSV exports](csv) make the data available for independent review.

### DAX calculations

The report contains **12 measures and two calculated tables**. The examples below show how order counts, margins and growth respond to report filters.

**Counting orders.** Order `SO-00001` contains a keyboard, a shelf and a speaker. It contributes three sales lines and one order. Counting distinct order IDs also avoids counting it twice when reviewing multiple categories together.

```dax
Total Orders =
DISTINCTCOUNT(SalesData[OrderID])
```

**Calculating gross margin.** Dividing total profit by total sales gives higher-value transactions their appropriate weight when users filter the report.

```dax
Profit Margin =
DIVIDE([Total Profit], [Total Sales])
```

**Measuring growth.** The prior-year measure shifts the selected dates back one year. The growth measure compares current sales with that matching period. The first year stays blank because there is no earlier comparison in the dataset.

```dax
Sales PY =
CALCULATE(
    [Total Sales],
    SAMEPERIODLASTYEAR(DimDate[Date])
)
```

```dax
Sales YoY % =
DIVIDE(
    [Total Sales] - [Sales PY],
    [Sales PY]
)
```

[Read all DAX definitions](dax.md) · [Inspect the Power Query steps](power-query.md)

## Run the project

### Open the dashboard

1. On GitHub, select **Code → Download ZIP** and extract the archive.
2. Open [Sales_Performance_Dashboard_Anuskha_Maity.pbix](Sales_Performance_Dashboard_Anuskha_Maity.pbix) in Power BI Desktop on Windows. The report includes saved data and the custom visual.
3. Select **Overview** and clear the filters. Confirm that the cards show ₹39.25M in sales, ₹7.88M in profit and a 20.08% margin.
4. Select **2026** and **East**. Compare the sales card with the result from the same selection in **AI Sales Assistant**. The card may display a rounded value.

**Without Power BI Desktop**, review the [four screenshots](screenshots) 

### Refresh from the Excel workbook

The PBIX retains the original computer’s Excel file path. To refresh on another computer, open **Home → Transform data**. In Power Query Editor, select **Home → Data source settings**, choose the workbook and click **Change Source**. Browse to [Sales_Performance.xlsx](Sales_Performance.xlsx), confirm the selection, then choose **Close & Apply** and refresh.

### Connect Gemini if desired

1. Review the [Python helper](gemini_helper.py) and run [Start_Gemini.bat](Start_Gemini.bat) from the extracted `assistant` folder on your computer.
2. Enter your own [Google AI Studio API key](https://aistudio.google.com/apikey) in the helper’s masked field and select **Test connection**.
3. After the test succeeds, keep the helper open. Copy the temporary **12-character session code** into **Connect Gemini** in the report.
4. Ask a question, check the result against the report, then disconnect and close the helper.

**Privacy and cost.** Gemini receives the submitted question, the filtered summaries and up to three recent exchanges. API quotas or charges may apply. Keep keys and session codes out of chat, screenshots and commits. See the [assistant guide](README.md) for setup, troubleshooting and field bindings.

### Verify the results independently

From the extracted repository root, run the following command with Python 3.10 or later.

```shell
python data/verify.py
```

The [verification script](verify.py) checks the CSV files offline using the Python standard library. It recalculates line sales and profit, checks unique IDs and relationships, reproduces the headline KPIs and year comparisons, and confirms that each stored forecast falls within its monthly bounds. A successful run ends with `All CSV checks passed.`

## Next steps

- **Measure forecast accuracy.** Save each forecast before the corresponding month closes. Compare it with actual sales and calculate mean absolute error in rupees.
- **Evaluate promotions.** Compare similar products over comparable periods and measure how a change in discount affects both sales volume and gross profit.
- **Extend the assistant.** Add a distinct-order measure at the correct aggregation level so the assistant can answer questions about average order value without double-counting orders.

---

**Project by [Samit Kumar Desmukh](https://github.com/samitdesmukh)** · Power BI Desktop · Power Query · DAX · Excel · TypeScript · Python · Google Gemini API
