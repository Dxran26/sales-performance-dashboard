"""
2_analysis.py
--------------
STEP 2 of the project: Analyze the clean data.

What this file does:
1. Calculates KPIs (Total Revenue, Total Profit, Growth Rate)
2. Monthly, Quarterly, Yearly sales trends
3. Top-selling and low-performing products
4. Region-wise and Category-wise comparison
5. Saves all results as CSV files inside outputs/ (used later by the dashboard)

Run this file after cleaning: python 2_analysis.py
"""

import pandas as pd

CLEAN_FILE = "data/clean_sales_data.csv"
OUT_DIR = "outputs"


def load_clean_data():
    df = pd.read_csv(CLEAN_FILE, parse_dates=["Date"])
    return df


# ---------- KPIs ----------
def calculate_kpis(df):
    total_revenue = df["Revenue"].sum()
    total_profit = df["Profit"].sum()
    total_units = df["UnitsSold"].sum()
    avg_margin = df["ProfitMargin"].mean()

    # Growth rate: compare latest year revenue vs previous year revenue
    yearly = df.groupby("Year")["Revenue"].sum().sort_index()
    if len(yearly) >= 2:
        growth_rate = (yearly.iloc[-1] - yearly.iloc[-2]) / yearly.iloc[-2] * 100
    else:
        growth_rate = 0.0

    kpis = {
        "Total Revenue": round(total_revenue, 2),
        "Total Profit": round(total_profit, 2),
        "Total Units Sold": int(total_units),
        "Average Profit Margin (%)": round(avg_margin * 100, 2),
        "YoY Growth Rate (%)": round(growth_rate, 2),
    }
    return kpis


# ---------- Trends ----------
def monthly_trend(df):
    return (
        df.groupby(["Year", "Month", "MonthName"])["Revenue"]
        .sum()
        .reset_index()
        .sort_values(["Year", "Month"])
    )


def quarterly_trend(df):
    return df.groupby(["Year", "Quarter"])["Revenue"].sum().reset_index()


def yearly_trend(df):
    return df.groupby("Year")["Revenue"].sum().reset_index()


# ---------- Products ----------
def top_bottom_products(df, n=5):
    product_sales = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
    top = product_sales.head(n).reset_index()
    bottom = product_sales.tail(n).reset_index()
    return top, bottom


# ---------- Region & Category ----------
def region_comparison(df):
    return df.groupby("Region")["Revenue"].sum().sort_values(ascending=False).reset_index()


def category_comparison(df):
    return df.groupby("Category")["Revenue"].sum().sort_values(ascending=False).reset_index()


def main():
    df = load_clean_data()

    kpis = calculate_kpis(df)
    print("---- KPIs ----")
    for k, v in kpis.items():
        print(f"{k}: {v}")
    pd.DataFrame([kpis]).to_csv(f"{OUT_DIR}/kpis.csv", index=False)

    monthly_trend(df).to_csv(f"{OUT_DIR}/monthly_trend.csv", index=False)
    quarterly_trend(df).to_csv(f"{OUT_DIR}/quarterly_trend.csv", index=False)
    yearly_trend(df).to_csv(f"{OUT_DIR}/yearly_trend.csv", index=False)

    top, bottom = top_bottom_products(df)
    top.to_csv(f"{OUT_DIR}/top_products.csv", index=False)
    bottom.to_csv(f"{OUT_DIR}/low_products.csv", index=False)

    region_comparison(df).to_csv(f"{OUT_DIR}/region_comparison.csv", index=False)
    category_comparison(df).to_csv(f"{OUT_DIR}/category_comparison.csv", index=False)

    print(f"\nAll analysis result files saved inside: {OUT_DIR}/")


if __name__ == "__main__":
    main()
