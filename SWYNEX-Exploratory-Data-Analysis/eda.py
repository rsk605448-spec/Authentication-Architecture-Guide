"""SWYNEX Task 2: Exploratory Data Analysis.
Input: data/processed/online_retail_cleaned.csv
Run: python eda.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "processed" / "online_retail_cleaned.csv"
REPORTS = ROOT / "reports"
CHARTS = ROOT / "charts"
REPORTS.mkdir(exist_ok=True)
CHARTS.mkdir(exist_ok=True)

if not DATA.exists():
    raise FileNotFoundError(
        f"Add the Task 1 cleaned file at {DATA} before running this analysis."
    )

df = pd.read_csv(DATA, low_memory=False)
df.columns = [str(c).strip() for c in df.columns]
rename = {}
for col in df.columns:
    key = col.lower().replace(" ", "").replace("_", "")
    mapping = {
        "invoiceno": "InvoiceNo", "invoicedate": "InvoiceDate",
        "quantity": "Quantity", "unitprice": "UnitPrice",
        "customerid": "CustomerID", "description": "Description",
        "country": "Country", "totalprice": "TotalPrice"
    }
    if key in mapping:
        rename[col] = mapping[key]
df = df.rename(columns=rename)

required = ["InvoiceNo", "InvoiceDate", "Quantity", "UnitPrice"]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Missing required columns: {missing}")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
for col in ["Quantity", "UnitPrice"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
if "TotalPrice" not in df.columns:
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]
else:
    df["TotalPrice"] = pd.to_numeric(df["TotalPrice"], errors="coerce")

df = df.dropna(subset=required + ["TotalPrice"])
sales = df[(df.Quantity > 0) & (df.UnitPrice > 0) & (df.TotalPrice > 0)].copy()
sales["Month"] = sales.InvoiceDate.dt.to_period("M").astype(str)
sales["Weekday"] = sales.InvoiceDate.dt.day_name()

revenue = sales.TotalPrice.sum()
orders = sales.InvoiceNo.nunique()
aov = revenue / orders if orders else 0
products = sales.Description.nunique() if "Description" in sales else None
customers = None
if "CustomerID" in sales:
    customers = sales.loc[sales.CustomerID.astype(str).str.upper() != "UNKNOWN", "CustomerID"].nunique()

monthly = sales.groupby("Month", as_index=False).TotalPrice.sum()
monthly.to_csv(REPORTS / "monthly_sales.csv", index=False)
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(monthly.Month, monthly.TotalPrice, marker="o")
ax.set(title="Monthly revenue trend", xlabel="Month", ylabel="Revenue (£)")
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
fig.savefig(CHARTS / "monthly_revenue.png", dpi=160)
plt.close(fig)

if "Country" in sales:
    country = sales.groupby("Country", as_index=False).TotalPrice.sum().nlargest(10, "TotalPrice")
    country.to_csv(REPORTS / "top_countries.csv", index=False)
    country.sort_values("TotalPrice").plot.barh(x="Country", y="TotalPrice", legend=False, figsize=(9, 5), title="Top 10 countries by revenue")
    plt.xlabel("Revenue (£)"); plt.tight_layout()
    plt.savefig(CHARTS / "top_countries.png", dpi=160); plt.close()

if "Description" in sales:
    product = sales.groupby("Description", as_index=False).TotalPrice.sum().nlargest(10, "TotalPrice")
    product.to_csv(REPORTS / "top_products.csv", index=False)
    product.sort_values("TotalPrice").plot.barh(x="Description", y="TotalPrice", legend=False, figsize=(10, 5), title="Top 10 products by revenue")
    plt.xlabel("Revenue (£)"); plt.tight_layout()
    plt.savefig(CHARTS / "top_products.png", dpi=160); plt.close()

weekday = sales.groupby("Weekday").TotalPrice.sum().reindex(
    ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
).dropna()
weekday.to_csv(REPORTS / "weekday_revenue.csv")
weekday.plot.bar(title="Revenue by weekday", ylabel="Revenue (£)", figsize=(8, 4.5))
plt.tight_layout(); plt.savefig(CHARTS / "weekday_revenue.png", dpi=160); plt.close()

p99 = sales.TotalPrice.quantile(0.99)
highest_month = monthly.loc[monthly.TotalPrice.idxmax()]
lines = [
    "# Exploratory Data Analysis Report", "",
    "## Dataset overview",
    f"- Positive sales rows: **{len(sales):,}**",
    f"- Gross positive sales value: **£{revenue:,.2f}**",
    f"- Unique invoices: **{orders:,}**",
    f"- Average invoice value: **£{aov:,.2f}**",
    f"- Unique products: **{products:,}**" if products is not None else "- Product count unavailable",
    f"- Identified customers (UNKNOWN excluded): **{customers:,}**" if customers is not None else "- Customer count unavailable",
    "", "## Findings",
    f"1. Average invoice value is £{aov:,.2f}.",
    f"2. Monthly sales range from £{monthly.TotalPrice.min():,.2f} to £{monthly.TotalPrice.max():,.2f}.",
    f"3. Highest-revenue month is {highest_month.Month} (£{highest_month.TotalPrice:,.2f}).",
    f"4. High-value line items above the 99th percentile: {(sales.TotalPrice > p99).sum():,}. Review these rather than deleting automatically.",
    f"5. Revenue standard deviation per line item is £{sales.TotalPrice.std():,.2f}.",
    "", "## Interpretation",
    "This analysis includes positive-quantity and positive-price sales rows. Negative-quantity returns/cancellations are excluded, so the result is gross positive sales rather than net accounting revenue."
]
if "Country" in sales:
    lines.insert(13, f"- Leading country: {country.iloc[0].Country} (£{country.iloc[0].TotalPrice:,.2f}).")
if "Description" in sales:
    lines.insert(14, f"- Leading product: {product.iloc[0].Description} (£{product.iloc[0].TotalPrice:,.2f}).")
(REPORTS / "eda_report.md").write_text("\n".join(lines), encoding="utf-8")
print(f"EDA complete. Report saved to {REPORTS / 'eda_report.md'}")
