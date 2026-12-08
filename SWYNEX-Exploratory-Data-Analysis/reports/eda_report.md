# SWYNEX – Task 2: Exploratory Data Analysis

## Project objective
Explore the cleaned Online Retail transaction dataset and summarize its scale, sales performance, product/customer coverage, trends and potential anomalies.

## Dataset summary
The following aggregate figures were retained from the earlier Task 1 work:

| Measure | Result |
|---|---:|
| Transaction rows | 524,878 |
| Total positive sales value | £10,642,110.80 |
| Units sold | 5,572,420 |
| Unique products | 3,922 |
| Unique invoices | 19,960 |
| Identified customers (excluding UNKNOWN) | 4,338 |
| Average invoice value | £533.17 |
| Units per invoice (average) | 279.18 |
| Revenue per identified customer (simple average) | £2,453.23 |

## Five useful insights

1. **Substantial transaction volume:** 524,878 cleaned transaction lines provide enough records for transaction-, invoice-, product- and customer-level exploration.
2. **Meaningful sales value:** Positive sales total approximately **£10,642,110.80**, a useful baseline for monitoring sales performance.
3. **Broad product catalogue:** The dataset covers **3,922 unique products**, supporting product ranking and long-tail analysis.
4. **Order value benchmark:** Across 19,960 invoices, the simple average invoice value is **£533.17**. Comparing average and median values can help identify unusually large orders.
5. **Customer coverage:** There are **4,338 identified customers**, excluding records marked UNKNOWN. Unknown customer IDs remain in sales totals but are excluded from identified-customer counts.

## Charts
- `charts/dataset_volume.svg` – scale of the cleaned dataset.
- `charts/sales_kpis.svg` – total sales and average invoice value.
- `charts/retail_breadth.svg` – product, invoice and identified-customer counts.

## Trend and anomaly analysis
The included `eda.py` script performs detailed analysis when the cleaned Task 1 CSV is added. It generates:
- Monthly revenue trend.
- Top 10 countries by revenue.
- Top 10 products by revenue.
- Revenue by weekday.
- High-value line-item check using the 99th percentile.
- Summary tables and an automatically generated report.

## Important data limitation
The original cleaned CSV was not available when this report was assembled. The charts therefore visualize preserved aggregate Task 1 metrics, not month-by-month or country-level trends. The script computes detailed trends and anomaly checks from the cleaned CSV when supplied.

## Conclusion
The available aggregate metrics indicate high transaction volume, a broad product range and thousands of identified customers. Detailed time, country, product and anomaly findings should be generated and checked using the cleaned Task 1 CSV before interpreting them as actual trends.