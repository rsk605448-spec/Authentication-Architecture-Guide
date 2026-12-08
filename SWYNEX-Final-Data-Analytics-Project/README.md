# SWYNEX Final Data Analytics Project

**Project:** Online Retail Sales Analysis and Interactive Dashboard  
**Submission:** Internship Task 4  
**Tools:** Python, Pandas, Streamlit, Plotly

## Project overview
This repository combines the earlier data cleaning, exploratory analysis and dashboard work into one end-to-end case study. It documents the business problem, dataset, cleaning rules, KPI definitions, analysis approach, interactive dashboard and business recommendations.

## Start here
- FINAL_PROJECT_REPORT.md – complete case study
- analysis.py – reproducible cleaning, KPI and grouped analysis
- dashboard_app.py – interactive dashboard
- requirements.txt – dependencies

## Run the analysis
    python -m pip install -r requirements.txt
    python analysis.py

The script downloads the public UCI workbook on first run, or reads data/Online Retail.xlsx if provided locally. It writes KPI and grouped analysis outputs to outputs/.

## Run the dashboard
    python -m streamlit run dashboard_app.py

The dashboard has date, country and product filters, KPI cards, monthly sales, top products, country and weekday charts, and a filtered transaction table with CSV export.

## Dataset
Chen, D. (2015). Online Retail. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33  
Currency: GBP. Dataset period: December 2010 to December 2011.

## Metric note
The Task 2 working summary recorded 524,878 included lines and £10,642,110.80 positive sales value. The scripts recompute metrics from the UCI workbook using the documented positive-sales filters. Reconcile outputs/kpis.csv against the exact Task 1 cleaned dataset before treating the carried-forward baseline as audited. Positive sales value is not net accounting revenue.

## Attribution
Dataset: Chen (2015), UCI Machine Learning Repository. Retain source attribution and comply with the dataset's CC BY 4.0 license.
