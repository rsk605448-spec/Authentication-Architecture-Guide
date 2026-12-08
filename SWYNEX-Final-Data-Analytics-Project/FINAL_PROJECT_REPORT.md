# SWYNEX Final Data Analytics Case Study
## Online Retail Sales Analysis and Interactive Dashboard

**Task:** SWYNEX Internship – Task 4  
**Tools:** Python, Pandas, Streamlit, Plotly  
**Dataset:** UCI Online Retail (2010–2011)  
**Currency:** GBP (£)

## 1. Executive summary
This project combines data preparation, exploratory data analysis and an interactive dashboard into one end-to-end retail analytics case study. It turns invoice-line records into sales, order, unit, product and customer measures, then provides filters to explore performance by date, country and product.

The Task 2 working summary recorded 524,878 included transaction lines, £10,642,110.80 positive sales value, 5,572,420 units, 3,922 products, 19,960 invoices and 4,338 identified customers. These are carried-forward figures and must be reconciled by running the included script against the exact Task 1 cleaned file before treating them as audited totals.

## 2. Problem statement
An online retailer generates large volumes of invoice-line data. Without structured analysis, managers may struggle to monitor sales, understand product contribution, compare geographic demand and detect changes over time.

**Business question:** How can transaction data be cleaned, analyzed and presented in an interactive dashboard to support better retail sales decisions?

Objectives:
- Prepare a consistent dataset for analysis.
- Calculate clear sales and customer KPIs.
- Explore monthly, product, country and weekday patterns.
- Build an interactive dashboard with useful filters.
- Convert the analysis into practical business recommendations.

## 3. Dataset information
The project uses the Online Retail dataset by Daqing Chen, published by the UCI Machine Learning Repository.

- Source: https://doi.org/10.24432/C5BW33
- Period: 1 December 2010 to 9 December 2011.
- Context: a UK-based online retailer selling gifts and household products.
- Grain: one invoice line per record.
- Key fields: InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID and Country.
- Currency: Pound sterling (GBP).

The source includes purchases and cancellation/return-related records, so the sales scope must be defined before calculating KPIs.

## 4. Cleaning process
The reproducible preparation logic in the Python script and dashboard:
1. Standardizes column names and trims text fields.
2. Parses InvoiceDate as a date-time value.
3. Converts Quantity and UnitPrice to numeric values.
4. Normalizes CustomerID as text and preserves missing IDs.
5. Excludes invoice numbers beginning with C from the positive-sales view.
6. Excludes rows where Quantity is zero or negative.
7. Excludes rows where UnitPrice is zero or negative.
8. Excludes missing or blank product descriptions.
9. Excludes invalid invoice dates.
10. Calculates line sales as Quantity multiplied by UnitPrice.

**Scope limitation:** this is a positive-sales analysis, not a net-revenue or accounting reconciliation. It does not deduct refunds, shipping, taxes, discounts outside the source fields, or operating costs. Rows with missing CustomerID remain in sales totals but are excluded from the identified-customer KPI.

## 5. Analysis and KPI definitions

| KPI | Definition |
|---|---|
| Sales value | Sum of Quantity × UnitPrice for included lines |
| Orders | Distinct invoice count |
| Units sold | Sum of Quantity |
| Identified customers | Distinct non-missing CustomerID |
| Products | Distinct StockCode |
| Average order value | Sales value divided by distinct orders |
| Units per order | Units sold divided by distinct orders |

### Task 2 baseline figures

| Measure | Working result |
|---|---:|
| Included transaction lines | 524,878 |
| Positive sales value | £10,642,110.80 |
| Units sold | 5,572,420 |
| Distinct products | 3,922 |
| Distinct invoices | 19,960 |
| Identified customers | 4,338 |
| Average invoice value | About £533.17 |
| Units per invoice | About 279.18 |

The script recomputes these measures from the source workbook. Differences may occur if the Task 1 cleaning rules or source version differ.

Analysis dimensions:
- Monthly sales to investigate seasonality and changes over time.
- Product contribution to identify high-value products.
- Country contribution to compare geographic sales concentration.
- Weekday sales to examine differences by day.
- Transaction-level review to inspect included invoice lines.

The dashboard calculates these groupings from the data and active filters. This report does not assert a specific peak month, top country or top product without a fresh run of the source data.

## 6. Interactive dashboard
The dashboard is implemented with Streamlit and Plotly.

Components:
- KPI cards for sales value, orders, units, identified customers and products.
- Date range, country and product filters.
- Monthly sales trend.
- Top 10 products by sales value.
- Sales by country.
- Sales by weekday.
- Filtered transaction detail table and CSV export.

Run locally from this folder:

    python -m pip install -r requirements.txt
    python -m streamlit run dashboard_app.py

The app downloads the public UCI workbook on first run. If download is blocked, save the workbook as data/Online Retail.xlsx.

## 7. Key business insights and recommendations
1. **Sales scale:** the Task 2 baseline records more than £10.6 million in positive sales value. Monitor sales alongside order and unit volume rather than relying on one KPI.
2. **Order economics:** the documented average invoice value is about £533.17. Use it as a comparison baseline, not as profit or customer lifetime value.
3. **Customer identity gaps:** 4,338 identified customers were counted, with missing CustomerID rows excluded from this KPI. Improving customer-ID capture would strengthen repeat-purchase and retention analysis.
4. **Product assortment:** 3,922 distinct products are represented. Use the dashboard ranking to guide product reviews, but combine sales value with margin, inventory and return rates before making purchasing decisions.
5. **Geographic concentration:** country comparisons can guide market reviews. Assess delivery cost, margin and return rates before changing country-level investment.
6. **Seasonality and timing:** monthly and weekday views can help investigate demand timing. Validate patterns across periods before changing staffing, promotions or replenishment.

These are decision-support recommendations, not causal findings. Margin, inventory, marketing and shipping data would be needed for profitability conclusions.

## 8. Limitations
- Historical dataset ending in December 2011; it does not represent today's retail market.
- Positive-sales scope excludes cancellations and non-positive lines.
- Missing customer IDs limit customer-level analysis.
- The source does not provide full cost, gross margin, inventory or marketing-spend information.
- Baseline figures are carried forward from Task 2 and require reconciliation against the exact Task 1 cleaned file.

## 9. Conclusion
The project demonstrates an end-to-end analytics workflow: defining a business problem, understanding and preparing data, calculating KPIs, exploring sales dimensions, building an interactive dashboard and translating results into business recommendations. The dashboard enables managers to inspect performance by date, country and product and export filtered records for further review.

## 10. Reference
Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33
