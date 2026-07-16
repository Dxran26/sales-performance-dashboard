"""
1_data_cleaning.py
--------------------
STEP 1 of the project: Import raw data and clean it.

What this file does:
1. Loads the raw CSV file
2. Removes duplicate rows
3. Handles missing values (nulls)
4. Fixes data types (dates, numbers)
5. Saves a clean CSV file ready for analysis

Run this file first: python 1_data_cleaning.py
"""

import pandas as pd

RAW_FILE = "data/raw_sales_data.csv"
CLEAN_FILE = "data/clean_sales_data.csv"


def load_data(path):
    print(f"Loading raw data from: {path}")
    df = pd.read_csv(path)
    print(f"Raw rows loaded: {len(df)}")
    return df


def clean_data(df):
    # ---- Step A: Fix data types ----
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # ---- Step B: Remove exact duplicate rows ----
    before = len(df)
    df = df.drop_duplicates()
    print(f"Removed {before - len(df)} duplicate rows")

    # ---- Step C: Handle missing values ----
    # Region: fill missing with "Unknown" (safer than guessing)
    df["Region"] = df["Region"].fillna("Unknown")

    # UnitsSold & UnitPrice: fill missing using median of that Category
    # (median is better than mean here, because it is not affected by outliers)
    df["UnitsSold"] = df.groupby("Category")["UnitsSold"].transform(
        lambda x: x.fillna(x.median())
    )
    df["UnitPrice"] = df.groupby("Category")["UnitPrice"].transform(
        lambda x: x.fillna(x.median())
    )

    # Recalculate Revenue wherever it was missing or now inconsistent
    df["Revenue"] = df["UnitsSold"] * df["UnitPrice"]

    # Drop rows where Date is still missing (can't analyze trends without a date)
    before = len(df)
    df = df.dropna(subset=["Date"])
    print(f"Removed {before - len(df)} rows with missing Date")

    # ---- Step D: Add helpful extra columns for analysis ----
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["MonthName"] = df["Date"].dt.strftime("%b")
    df["Quarter"] = df["Date"].dt.quarter
    df["ProfitMargin"] = (df["Profit"] / df["Revenue"]).round(4)

    df = df.reset_index(drop=True)
    return df


def main():
    df_raw = load_data(RAW_FILE)
    df_clean = clean_data(df_raw)

    df_clean.to_csv(CLEAN_FILE, index=False)
    print(f"\nClean data saved to: {CLEAN_FILE}")
    print(f"Final rows: {len(df_clean)}")
    print("\nPreview:")
    print(df_clean.head())


if __name__ == "__main__":
    main()
