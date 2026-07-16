"""
3_dashboard.py
---------------
STEP 3 of the project: Interactive Dashboard (built with Python + Streamlit).

Power BI and Tableau are separate paid/desktop tools. Since you want everything
in Python, Streamlit is the best free Python library to build an interactive
web dashboard, with filters, charts and KPI cards - just like Power BI/Tableau.

How to run this dashboard:
    streamlit run 3_dashboard.py

This opens a local website in your browser with the full dashboard.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Sales Performance Dashboard", layout="wide")

CLEAN_FILE = "data/clean_sales_data.csv"


@st.cache_data
def load_data():
    df = pd.read_csv(CLEAN_FILE, parse_dates=["Date"])
    return df


df = load_data()

# ---------------- Sidebar Filters ----------------
st.sidebar.header("Filters")

years = sorted(df["Year"].unique())
selected_years = st.sidebar.multiselect("Year", years, default=years)

regions = sorted(df["Region"].unique())
selected_regions = st.sidebar.multiselect("Region", regions, default=regions)

categories = sorted(df["Category"].unique())
selected_categories = st.sidebar.multiselect("Category", categories, default=categories)

filtered = df[
    df["Year"].isin(selected_years)
    & df["Region"].isin(selected_regions)
    & df["Category"].isin(selected_categories)
]

# ---------------- Title ----------------
st.title("📊 Sales Performance Dashboard")
st.caption("Built with Python, Pandas, Plotly and Streamlit")

# ---------------- KPI Cards ----------------
total_revenue = filtered["Revenue"].sum()
total_profit = filtered["Profit"].sum()
total_units = filtered["UnitsSold"].sum()
avg_margin = filtered["ProfitMargin"].mean() * 100 if len(filtered) else 0

yearly = filtered.groupby("Year")["Revenue"].sum().sort_index()
if len(yearly) >= 2:
    growth_rate = (yearly.iloc[-1] - yearly.iloc[-2]) / yearly.iloc[-2] * 100
else:
    growth_rate = 0.0

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Total Profit", f"₹{total_profit:,.0f}")
col3.metric("Units Sold", f"{total_units:,.0f}")
col4.metric("Avg Profit Margin", f"{avg_margin:.1f}%")
col5.metric("YoY Growth", f"{growth_rate:.1f}%")

st.divider()

# ---------------- Trends ----------------
st.subheader("Sales Trends")

tab1, tab2, tab3 = st.tabs(["Monthly", "Quarterly", "Yearly"])

with tab1:
    monthly = (
        filtered.groupby(["Year", "Month", "MonthName"])["Revenue"]
        .sum()
        .reset_index()
        .sort_values(["Year", "Month"])
    )
    monthly["Period"] = monthly["MonthName"] + " " + monthly["Year"].astype(str)
    fig = px.line(monthly, x="Period", y="Revenue", markers=True, title="Monthly Revenue Trend")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    quarterly = filtered.groupby(["Year", "Quarter"])["Revenue"].sum().reset_index()
    quarterly["Period"] = "Q" + quarterly["Quarter"].astype(str) + " " + quarterly["Year"].astype(str)
    fig = px.bar(quarterly, x="Period", y="Revenue", title="Quarterly Revenue Trend")
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    yearly_df = filtered.groupby("Year")["Revenue"].sum().reset_index()
    fig = px.bar(yearly_df, x="Year", y="Revenue", title="Yearly Revenue Trend", text_auto=".2s")
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- Products ----------------
st.subheader("Product Performance")

colA, colB = st.columns(2)

product_sales = filtered.groupby("Product")["Revenue"].sum().sort_values(ascending=False)

with colA:
    top5 = product_sales.head(5).reset_index()
    fig = px.bar(top5, x="Revenue", y="Product", orientation="h", title="Top 5 Selling Products")
    fig.update_layout(yaxis=dict(autorange="reversed"))
    st.plotly_chart(fig, use_container_width=True)

with colB:
    low5 = product_sales.tail(5).reset_index()
    fig = px.bar(low5, x="Revenue", y="Product", orientation="h", title="5 Low-Performing Products")
    fig.update_layout(yaxis=dict(autorange="reversed"))
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- Region & Category ----------------
st.subheader("Region & Category Comparison")

colC, colD = st.columns(2)

with colC:
    region_df = filtered.groupby("Region")["Revenue"].sum().reset_index()
    fig = px.pie(region_df, names="Region", values="Revenue", title="Revenue by Region", hole=0.4)
    st.plotly_chart(fig, use_container_width=True)

with colD:
    category_df = filtered.groupby("Category")["Revenue"].sum().reset_index()
    fig = px.bar(category_df, x="Category", y="Revenue", title="Revenue by Category", color="Category")
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- Raw Data ----------------
with st.expander("View Filtered Raw Data"):
    st.dataframe(filtered)
