# Sales Performance Dashboard (Python Project)

A complete beginner-friendly project: clean raw sales data, analyze it,
and view it in an interactive dashboard — all using Python.

## Project Structure

```
sales_dashboard/
├── data/
│   ├── raw_sales_data.csv      <- messy sample data (nulls + duplicates)
│   └── clean_sales_data.csv    <- created after Step 1
├── outputs/                    <- analysis result CSVs, created after Step 2
├── generate_data.py            <- (optional) creates the sample raw data
├── 1_data_cleaning.py          <- Step 1: clean the data
├── 2_analysis.py               <- Step 2: analyze trends, KPIs, top products
├── 3_dashboard.py              <- Step 3: interactive dashboard (Streamlit)
├── requirements.txt
└── README.md
```

## How to Run (in order)

### 0. Install the required libraries
```bash
pip install -r requirements.txt
```

### 1. Clean the data
```bash
python 1_data_cleaning.py
```
This removes duplicates, fills missing values, and saves `data/clean_sales_data.csv`.

### 2. Run the analysis
```bash
python 2_analysis.py
```
This prints KPIs in your terminal and saves all result tables inside `outputs/`.

### 3. Launch the interactive dashboard
```bash
streamlit run 3_dashboard.py
```
This opens a dashboard in your browser with:
- KPI cards (Revenue, Profit, Units Sold, Margin, Growth Rate)
- Monthly / Quarterly / Yearly trend charts
- Top 5 and Low 5 performing products
- Region-wise and Category-wise comparison
- Filters in the sidebar (Year, Region, Category)

## Using Your Own Dataset

Replace `data/raw_sales_data.csv` with your own sales CSV. Make sure it has
similar columns (or edit the column names inside `1_data_cleaning.py` to match
your file): `Date, Region, Category, Product, UnitsSold, UnitPrice, Revenue, Cost, Profit`.

## Why Streamlit instead of Power BI / Tableau?

Power BI and Tableau are separate desktop/cloud tools (not Python code).
Since you wanted the whole project built with Python, Streamlit + Plotly is
the closest free, code-based equivalent — it gives you the same kind of
interactive dashboard, filters, and charts, but everything lives in your
Python files.

## What You Learn From This Project

- `pandas`: reading CSVs, cleaning data, grouping, aggregating
- Handling nulls and duplicates the right way (not just dropping everything)
- Calculating business KPIs (Revenue, Profit, Growth Rate, Margin)
- `plotly`: interactive charts
- `streamlit`: turning Python scripts into a web dashboard
