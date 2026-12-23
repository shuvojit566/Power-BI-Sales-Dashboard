#  Sales Performance Dashboard (Power BI)

##  Overview
The **Sales Performance Dashboard** is an interactive Power BI report designed to provide clear, actionable insights into retail sales data. Featuring a modern dark-themed interface, this dashboard enables stakeholders to track daily sales trends, evaluate product and customer performance, monitor regional distribution, and view future sales forecasts at a glance.

---

##  Key Features & Visuals

This single-page executive dashboard is organized into the following core sections:
<img width="1312" height="735" alt="Screenshot 2026-12-23 215720" src="https://github.com/user-attachments/assets/9f4d9084-b2b2-4b6d-be58-fc143f25bcb3" />


### 1. Interactive Slicers (Filters)
Located on the right panel for quick, dynamic filtering across all charts:
* **Category:** Filter the entire dashboard by **Furniture**, **Office Supplies**, or **Technology**.
* **Region:** Slice data geographically across **Central**, **South**, **East**, and **West** regions.

### 2. Data Visualizations
* **Sum of Sales Over Time (Column Chart):** Displays granular sales figures broken down by *Year, Quarter, Month, and Day*, allowing users to spot daily peaks and seasonal trends.
* **Performance by Product ID (Bar Chart):** Highlights top-performing and underperforming products, making it easy to identify bestsellers as well as items with negative values (e.g., losses or returns).
* **Sales by Customer Name (Bar Chart):** Tracks individual customer contributions to identify key accounts and top buyers.
* **Sales Forecast (Line Chart):** Shows historical sales performance alongside a predictive **forecast** shaded area (extending into future quarters/years) to support data-driven inventory and revenue planning.
* **Regional Map:** A geographical map visualization highlighting the distribution of sales across North America (United States).

---

##  Data Model
* **Primary Table:** `Orders`
* **Key Fields Used:**
  * Order Date (Hierarchy: Year, Quarter, Month, Day)
  * Product ID
  * Customer Name
  * Category
  * Region
  * Sales / Profit metrics

---

##  How to Use This Dashboard

1. **Open the File:** Download and open the `.pbix` file using **Power BI Desktop** (free download from the Microsoft Store or Power BI website).
2. **Interact with Filters:** Click on any **Category** or **Region** tile on the right side to dynamically update all visuals on the page. Hold `Ctrl` + click to select multiple tiles.
3. **Cross-Filtering:** Click directly on any bar, column, or customer name within a chart to cross-filter the rest of the dashboard for that specific item.
4. **Drill Down:** Use the drill-down arrows on the time-series charts to switch between yearly, quarterly, monthly, and daily views.
5. **Refresh Data:** If you connect this dashboard to an updated Excel/CSV or SQL data source, click **Refresh** in the **Home** ribbon to update all metrics.

---

##  Tools & Technologies
* **Microsoft Power BI Desktop** (Data Modeling, DAX, Forecasting, Interactive Visualizations)

---

##  Author
* **Name:** Shuvojit Biswas
* **LinkedIn:** https://www.linkedin.com/in/shuvojitbiswas2001


*Feel free to reach out if you have any questions or feedback regarding this dashboard!*
