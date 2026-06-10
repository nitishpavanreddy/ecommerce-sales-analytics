import pandas as pd
import sqlite3

# ── Load clean data into SQLite ────────────────────
df = pd.read_csv('data/clean_sales.csv')
conn = sqlite3.connect('data/ecommerce.db')
df.to_sql('orders', conn, if_exists='replace', index=False)
print("Database created ✅")

# ── Query 1: Revenue by Category ──────────────────
q1 = pd.read_sql_query("""
    SELECT 
        Category,
        COUNT(*) AS total_orders,
        ROUND(SUM(Sales), 2) AS total_revenue,
        ROUND(AVG(Sales), 2) AS avg_order_value,
        ROUND(SUM(Profit), 2) AS total_profit
    FROM orders
    GROUP BY Category
    ORDER BY total_revenue DESC
""", conn)
print("\n--- Revenue by Category ---")
print(q1.to_string(index=False))

# ── Query 2: Monthly Revenue Trend ────────────────
q2 = pd.read_sql_query("""
    SELECT 
        strftime('%Y-%m', "Order Date") AS month,
        COUNT(*) AS orders,
        ROUND(SUM(Sales), 2) AS revenue
    FROM orders
    GROUP BY month
    ORDER BY month
""", conn)
print("\n--- Monthly Revenue Trend ---")
print(q2.to_string(index=False))

# ── Query 3: Top 5 Regions by Revenue ─────────────
q3 = pd.read_sql_query("""
    SELECT 
        Region,
        COUNT(*) AS total_orders,
        ROUND(SUM(Sales), 2) AS total_revenue,
        ROUND(SUM(Profit), 2) AS total_profit
    FROM orders
    GROUP BY Region
    ORDER BY total_revenue DESC
    LIMIT 5
""", conn)
print("\n--- Top Regions ---")
print(q3.to_string(index=False))

# ── Query 4: Best Selling Sub-Categories ──────────
q4 = pd.read_sql_query("""
    SELECT 
        "Sub-Category",
        SUM(Quantity) AS units_sold,
        ROUND(SUM(Sales), 2) AS revenue,
        RANK() OVER (ORDER BY SUM(Sales) DESC) AS rank
    FROM orders
    GROUP BY "Sub-Category"
    ORDER BY revenue DESC
    LIMIT 10
""", conn)
print("\n--- Top 10 Sub-Categories ---")
print(q4.to_string(index=False))

# ── Query 5: Payment Mode Analysis ────────────────
q5 = pd.read_sql_query("""
    SELECT 
        "Payment Mode",
        COUNT(*) AS transactions,
        ROUND(SUM(Sales), 2) AS revenue,
        ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders), 1) AS pct
    FROM orders
    GROUP BY "Payment Mode"
    ORDER BY revenue DESC
""", conn)
print("\n--- Payment Mode Analysis ---")
print(q5.to_string(index=False))

conn.close()
print("\nAll SQL queries done! ✅")