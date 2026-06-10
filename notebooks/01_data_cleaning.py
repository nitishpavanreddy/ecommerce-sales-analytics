import pandas as pd
import numpy as np

# ── Load data ──────────────────────────────────────
df = pd.read_csv('data/Ecommerce_Sales_Data_2024_2025.csv')
print(f"Raw data: {df.shape[0]} rows, {df.shape[1]} columns")

# ── Check missing values ───────────────────────────
print("\nMissing values in each column:")
print(df.isnull().sum())

# ── Remove duplicates ──────────────────────────────
before = len(df)
df = df.drop_duplicates()
print(f"\nDuplicates removed: {before - len(df)}")

# ── Fix date column ────────────────────────────────
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Month']      = df['Order Date'].dt.month
df['Month Name'] = df['Order Date'].dt.strftime('%b')
df['Year']       = df['Order Date'].dt.year

# ── Fix data types ─────────────────────────────────
df['Sales']    = df['Sales'].astype(float).round(2)
df['Profit']   = df['Profit'].astype(float).round(2)
df['Discount'] = df['Discount'].astype(float).round(2)

# ── Add useful columns ─────────────────────────────
df['Profit Margin %'] = ((df['Profit'] / df['Sales']) * 100).round(2)

# ── Summary stats ──────────────────────────────────
print("\n--- Business Summary ---")
print(f"Total Revenue  : ${df['Sales'].sum():,.2f}")
print(f"Total Profit   : ${df['Profit'].sum():,.2f}")
print(f"Total Orders   : {df['Order ID'].nunique()}")
print(f"Avg Order Value: ${df['Sales'].mean():,.2f}")
print(f"Avg Discount   : {df['Discount'].mean()*100:.1f}%")
print(f"Date Range     : {df['Order Date'].min().date()} → {df['Order Date'].max().date()}")

# ── Save cleaned file ──────────────────────────────
df.to_csv('data/clean_sales.csv', index=False)
print("\nSaved: data/clean_sales.csv ✅")