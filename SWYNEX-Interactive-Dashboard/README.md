# SWYNEX – Interactive Retail Dashboard (Task 3)

An interactive retail sales dashboard built with **Python, Streamlit, Pandas and Plotly** using the same UCI Online Retail dataset analyzed in Task 2.

## Dashboard features
- KPI cards: sales value, orders, units sold, identified customers and products
- Date range, country and product filters
- Monthly sales trend
- Top 10 products by sales
- Sales by country
- Sales by weekday
- Filtered transaction table with CSV export

## Run locally (Windows)
1. Install Python 3.10 or later.
2. Download or clone this project folder.
3. Open Terminal / PowerShell inside the folder.
4. Run:
   ```powershell
   py -m pip install -r requirements.txt
   py -m streamlit run app.py
   ```
5. The dashboard opens in your browser. On first run, the app downloads the public UCI workbook. If automatic download is blocked, download **Online Retail.xlsx** from the UCI source and place it in `data/Online Retail.xlsx`.

## Data preparation
The app reproduces the Task 2 positive-sales analytical logic: it excludes cancelled invoices, non-positive quantities, non-positive unit prices, missing/blank descriptions and invalid invoice dates. It calculates line sales as `Quantity × UnitPrice`. Rows with missing CustomerID are retained in sales totals; they are excluded only from the identified-customer KPI.

## Dataset and attribution
Chen, D. (2015). **Online Retail**. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33  
License: CC BY 4.0. Currency in the source dataset is GBP.

## Task 2 continuity
The Task 2 summary reported 524,878 positive-sales rows and £10,642,110.80 sales value. The app recalculates metrics from the source workbook at runtime, so dashboard totals should be checked against the exact cleaning version used for Task 2 before final evaluation.

## Files
- `app.py` – interactive dashboard
- `requirements.txt` – Python dependencies
- `data/` – optional local location for the source workbook
