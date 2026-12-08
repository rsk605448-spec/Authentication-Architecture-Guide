from pathlib import Path
import io
import pandas as pd

DATA_DIR = Path("data")
INPUT = DATA_DIR / "Online Retail.xlsx"
OUTPUT = Path("outputs")
OUTPUT.mkdir(exist_ok=True, parents=True)

def load_source():
    if INPUT.exists():
        return pd.read_excel(INPUT)
    import requests
    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx"
    response = requests.get(url, timeout=120)
    response.raise_for_status()
    return pd.read_excel(io.BytesIO(response.content))

def prepare(raw):
    df = raw.copy()
    df.columns = [str(c).strip() for c in df.columns]
    df["InvoiceNo"] = df["InvoiceNo"].astype(str).str.strip()
    df["Description"] = df["Description"].astype("string").str.strip()
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")
    df["CustomerID"] = df["CustomerID"].astype("string").str.replace(r"\\.0$", "", regex=True)
    clean = df[
        ~df["InvoiceNo"].str.upper().str.startswith("C")
        & df["Quantity"].gt(0)
        & df["UnitPrice"].gt(0)
        & df["Description"].notna()
        & df["Description"].ne("")
        & df["InvoiceDate"].notna()
    ].copy()
    clean["Sales"] = clean["Quantity"] * clean["UnitPrice"]
    clean["Month"] = clean["InvoiceDate"].dt.to_period("M").astype(str)
    clean["Weekday"] = clean["InvoiceDate"].dt.day_name()
    return clean

def main():
    raw = load_source()
    df = prepare(raw)
    kpis = {
        "raw_rows": len(raw),
        "clean_rows": len(df),
        "sales_value_gbp": round(df["Sales"].sum(), 2),
        "units_sold": int(df["Quantity"].sum()),
        "orders": int(df["InvoiceNo"].nunique()),
        "products": int(df["StockCode"].nunique()),
        "identified_customers": int(df["CustomerID"].nunique()),
        "average_order_value_gbp": round(df["Sales"].sum() / df["InvoiceNo"].nunique(), 2),
        "average_units_per_order": round(df["Quantity"].sum() / df["InvoiceNo"].nunique(), 2),
    }
    pd.Series(kpis, name="value").to_csv(OUTPUT / "kpis.csv", header=True)
    df.groupby("Month", as_index=False).agg(sales_gbp=("Sales", "sum"), orders=("InvoiceNo", "nunique"), units=("Quantity", "sum")).to_csv(OUTPUT / "monthly_summary.csv", index=False)
    df.groupby("Country", as_index=False).agg(sales_gbp=("Sales", "sum"), orders=("InvoiceNo", "nunique"), units=("Quantity", "sum")).sort_values("sales_gbp", ascending=False).to_csv(OUTPUT / "country_summary.csv", index=False)
    df.groupby("Description", as_index=False).agg(sales_gbp=("Sales", "sum"), units=("Quantity", "sum"), orders=("InvoiceNo", "nunique")).sort_values("sales_gbp", ascending=False).head(20).to_csv(OUTPUT / "top_products.csv", index=False)
    df.groupby("Weekday", as_index=False).agg(sales_gbp=("Sales", "sum"), orders=("InvoiceNo", "nunique"), units=("Quantity", "sum")).to_csv(OUTPUT / "weekday_summary.csv", index=False)
    df.to_csv(OUTPUT / "online_retail_cleaned.csv", index=False)
    print(pd.Series(kpis).to_string())
    print(f"\\nSaved outputs to: {OUTPUT.resolve()}")

if __name__ == "__main__":
    main()
