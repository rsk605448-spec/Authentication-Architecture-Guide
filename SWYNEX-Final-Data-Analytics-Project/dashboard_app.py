import io
import zipfile
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="SWYNEX | Retail Intelligence", page_icon="📊", layout="wide")

DATA_DIR = Path("data")
LOCAL_FILE = DATA_DIR / "Online Retail.xlsx"
UCI_XLSX = "https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx"
UCI_ZIP = "https://archive.ics.uci.edu/static/public/352/online%2Bretail.zip"

@st.cache_data(show_spinner="Loading and preparing the UCI Online Retail dataset...")
def load_data():
    DATA_DIR.mkdir(exist_ok=True)
    if LOCAL_FILE.exists():
        raw = pd.read_excel(LOCAL_FILE)
    else:
        import requests
        response = requests.get(UCI_XLSX, timeout=120)
        response.raise_for_status()
        raw = pd.read_excel(io.BytesIO(response.content))

    raw.columns = [str(c).strip() for c in raw.columns]
    raw["InvoiceNo"] = raw["InvoiceNo"].astype(str).str.strip()
    raw["Description"] = raw["Description"].astype("string").str.strip()
    raw["InvoiceDate"] = pd.to_datetime(raw["InvoiceDate"], errors="coerce")
    raw["Quantity"] = pd.to_numeric(raw["Quantity"], errors="coerce")
    raw["UnitPrice"] = pd.to_numeric(raw["UnitPrice"], errors="coerce")
    raw["CustomerID"] = raw["CustomerID"].astype("string").str.replace(r"\.0$", "", regex=True)

    # Match the Task 2 positive-sales analytical dataset:
    # exclude cancellations, non-positive quantities/prices, missing descriptions and invalid dates.
    clean = raw[
        ~raw["InvoiceNo"].str.upper().str.startswith("C")
        & raw["Quantity"].gt(0)
        & raw["UnitPrice"].gt(0)
        & raw["Description"].notna()
        & raw["Description"].ne("")
        & raw["InvoiceDate"].notna()
    ].copy()
    clean["Sales"] = clean["Quantity"] * clean["UnitPrice"]
    clean["Month"] = clean["InvoiceDate"].dt.to_period("M").astype(str)
    clean["OrderDate"] = clean["InvoiceDate"].dt.date
    clean["CustomerLabel"] = clean["CustomerID"].fillna("UNKNOWN")
    return clean

st.title("Retail Intelligence Dashboard")
st.caption("SWYNEX Internship · Task 3 · UCI Online Retail · Positive-sales analysis")
try:
    df = load_data()
except Exception as exc:
    st.error("Dataset could not be loaded. Check your internet connection or place the UCI workbook at data/Online Retail.xlsx.")
    st.code(str(exc))
    st.stop()

st.sidebar.header("Dashboard filters")
min_date = df["InvoiceDate"].min().date()
max_date = df["InvoiceDate"].max().date()
date_range = st.sidebar.date_input("Invoice date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
countries = sorted(df["Country"].dropna().unique().tolist())
selected_countries = st.sidebar.multiselect("Country", countries, default=countries)
products = sorted(df["Description"].dropna().unique().tolist())
selected_products = st.sidebar.multiselect("Product", products, default=[])
if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered = df[
    df["InvoiceDate"].dt.date.between(start_date, end_date)
    & df["Country"].isin(selected_countries)
]
if selected_products:
    filtered = filtered[filtered["Description"].isin(selected_products)]

sales = filtered["Sales"].sum()
orders = filtered["InvoiceNo"].nunique()
units = filtered["Quantity"].sum()
customers = filtered.loc[filtered["CustomerID"].notna(), "CustomerID"].nunique()
product_count = filtered["StockCode"].nunique()

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Sales value", f"£{sales:,.2f}")
k2.metric("Orders", f"{orders:,}")
k3.metric("Units sold", f"{units:,.0f}")
k4.metric("Identified customers", f"{customers:,}")
k5.metric("Products", f"{product_count:,}")

st.divider()
left, right = st.columns(2)
monthly = filtered.groupby(filtered["InvoiceDate"].dt.to_period("M").astype(str), as_index=False).agg(Sales=("Sales", "sum"))
monthly.columns = ["Month", "Sales"]
with left:
    st.subheader("Monthly sales trend")
    if not monthly.empty:
        st.plotly_chart(px.line(monthly, x="Month", y="Sales", markers=True, title="Sales by month"), use_container_width=True)
    else:
        st.info("No rows match the selected filters.")
top_products = filtered.groupby("Description", as_index=False).agg(Sales=("Sales", "sum")).nlargest(10, "Sales").sort_values("Sales")
with right:
    st.subheader("Top 10 products")
    if not top_products.empty:
        st.plotly_chart(px.bar(top_products, x="Sales", y="Description", orientation="h", title="Top products by sales"), use_container_width=True)
    else:
        st.info("No product data for this selection.")

left2, right2 = st.columns(2)
country_sales = filtered.groupby("Country", as_index=False).agg(Sales=("Sales", "sum")).nlargest(10, "Sales")
with left2:
    st.subheader("Sales by country")
    if not country_sales.empty:
        st.plotly_chart(px.bar(country_sales.sort_values("Sales"), x="Sales", y="Country", orientation="h"), use_container_width=True)
    else:
        st.info("No country data for this selection.")
daily = filtered.groupby(filtered["InvoiceDate"].dt.day_name(), as_index=False).agg(Sales=("Sales", "sum"))
day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
daily["Day"] = pd.Categorical(daily["InvoiceDate"], categories=day_order, ordered=True)
daily = daily.sort_values("Day")
daily = daily.rename(columns={"InvoiceDate": "Weekday"})
with right2:
    st.subheader("Sales by weekday")
    if not daily.empty:
        st.plotly_chart(px.bar(daily, x="Weekday", y="Sales"), use_container_width=True)
    else:
        st.info("No weekday data for this selection.")

st.subheader("Filtered transaction detail")
st.caption(f"Showing {len(filtered):,} transaction lines. Customer IDs marked UNKNOWN are excluded from the customer KPI, but their sales remain included.")
display_cols = ["InvoiceNo", "InvoiceDate", "Description", "Quantity", "UnitPrice", "Sales", "CustomerID", "Country"]
st.dataframe(filtered[display_cols].sort_values("InvoiceDate", ascending=False), use_container_width=True, hide_index=True)
st.download_button("Download filtered rows (CSV)", filtered[display_cols].to_csv(index=False).encode("utf-8"), "filtered_retail_transactions.csv", "text/csv")
st.caption("Source: Chen, D. (2015). Online Retail. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33 · Currency: GBP")
