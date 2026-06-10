# E-commerce Sales Analytics Dashboard

## Project Overview
End-to-end sales analytics project analyzing 5,000+ orders worth $534M revenue 
across categories, regions, and time periods using Python, SQL, and Power BI.

## Key Business Insights
- **Top Category:** Home Decor — $57.2M revenue (highest performing)
- **Top Region:** North — $143M revenue (24% of total)
- **Best Profit Margin:** Furniture — 15.3%
- **Top Product:** Sofa — $15.2M in sales
- **Payment Split:** All 5 payment modes equally distributed (~20% each)

## Tech Stack
| Tool | Purpose |
|------|---------|
| Python (Pandas, Matplotlib, Seaborn) | Data cleaning & EDA |
| SQL (SQLite) | Business queries & KPI analysis |
| Power BI | Interactive dashboard |

## Project Structure

## Dashboard Preview
![Revenue by Category](visuals/01_revenue_by_category.png)
![Monthly Trend](visuals/02_monthly_trend.png)
![Revenue by Region](visuals/03_revenue_by_region.png)

## SQL Highlights
- Revenue by category with COUNT, SUM, AVG aggregations
- Monthly revenue trend using strftime date functions
- Top regions ranking using RANK() window function
- Payment mode analysis with percentage calculations
- Top 10 sub-categories by revenue

## Dataset
- **Source:** Kaggle — E-Commerce Sales Dataset 2024-2025
- **Size:** 5,000 orders, 14 columns
- **Period:** October 2023 — October 2025