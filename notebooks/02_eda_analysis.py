import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

df = pd.read_csv('data/clean_sales.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Month']      = df['Order Date'].dt.to_period('M').astype(str)
df['Discount']   = df['Discount'] / 100  # fix discount scale

sns.set_style('whitegrid')
sns.set_palette('Blues_d')

# ── Chart 1: Revenue by Category ──────────────────
fig, ax = plt.subplots(figsize=(10, 5))
cat_rev = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
bars = ax.bar(cat_rev.index, cat_rev.values, color='#378ADD', edgecolor='white')
ax.set_title('Total Revenue by Category', fontsize=15, fontweight='bold')
ax.set_xlabel('Category')
ax.set_ylabel('Total Sales ($)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1e6:.1f}M'))
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2,
            bar.get_height() + 1e6,
            f'${bar.get_height()/1e6:.1f}M',
            ha='center', fontsize=10)
plt.tight_layout()
plt.savefig('visuals/01_revenue_by_category.png', dpi=150)
plt.close()
print("Chart 1 saved ✅")

# ── Chart 2: Monthly Revenue Trend ────────────────
fig, ax = plt.subplots(figsize=(14, 5))
monthly = df.groupby('Month')['Sales'].sum()
ax.plot(monthly.index, monthly.values,
        marker='o', color='#1D9E75', linewidth=2.5)
ax.fill_between(monthly.index, monthly.values,
                alpha=0.1, color='#1D9E75')
ax.set_title('Monthly Revenue Trend', fontsize=15, fontweight='bold')
ax.set_xlabel('Month')
ax.set_ylabel('Revenue ($)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1e6:.1f}M'))
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('visuals/02_monthly_trend.png', dpi=150)
plt.close()
print("Chart 2 saved ✅")

# ── Chart 3: Region Revenue Bar ───────────────────
fig, ax = plt.subplots(figsize=(8, 5))
region_rev = df.groupby('Region')['Sales'].sum().sort_values(ascending=True)
colors = ['#B5D4F4','#85B7EB','#378ADD','#185FA5']
region_rev.plot(kind='barh', ax=ax, color=colors, edgecolor='white')
ax.set_title('Revenue by Region', fontsize=15, fontweight='bold')
ax.set_xlabel('Total Sales ($)')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1e6:.0f}M'))
for i, v in enumerate(region_rev.values):
    ax.text(v + 1e6, i, f'${v/1e6:.1f}M', va='center', fontsize=10)
plt.tight_layout()
plt.savefig('visuals/03_revenue_by_region.png', dpi=150)
plt.close()
print("Chart 3 saved ✅")

# ── Chart 4: Top 10 Sub-Categories ────────────────
fig, ax = plt.subplots(figsize=(10, 6))
top_sub = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False).head(10)
sns.barplot(x=top_sub.values, y=top_sub.index, ax=ax, palette='Blues_d')
ax.set_title('Top 10 Sub-Categories by Revenue', fontsize=15, fontweight='bold')
ax.set_xlabel('Total Sales ($)')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1e6:.1f}M'))
plt.tight_layout()
plt.savefig('visuals/04_top_subcategories.png', dpi=150)
plt.close()
print("Chart 4 saved ✅")

# ── Chart 5: Profit Margin by Category ───────────
fig, ax = plt.subplots(figsize=(10, 5))
cat_margin = df.groupby('Category').apply(
    lambda x: (x['Profit'].sum() / x['Sales'].sum() * 100)).sort_values(ascending=False)
bars = ax.bar(cat_margin.index, cat_margin.values, color='#1D9E75', edgecolor='white')
ax.set_title('Profit Margin % by Category', fontsize=15, fontweight='bold')
ax.set_xlabel('Category')
ax.set_ylabel('Profit Margin (%)')
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2,
            bar.get_height() + 0.2,
            f'{bar.get_height():.1f}%',
            ha='center', fontsize=10)
plt.tight_layout()
plt.savefig('visuals/05_profit_margin.png', dpi=150)
plt.close()
print("Chart 5 saved ✅")

# ── Chart 6: Payment Mode Pie ─────────────────────
fig, ax = plt.subplots(figsize=(7, 7))
pay = df.groupby('Payment Mode')['Sales'].sum()
colors = ['#378ADD','#1D9E75','#BA7517','#7F77DD','#D4537E']
ax.pie(pay.values, labels=pay.index, autopct='%1.1f%%',
       colors=colors, startangle=140,
       wedgeprops={'edgecolor':'white','linewidth':2})
ax.set_title('Revenue by Payment Mode', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig('visuals/06_payment_mode.png', dpi=150)
plt.close()
print("Chart 6 saved ✅")

print("\nAll 6 charts saved in visuals/ folder! 🎉")
print("\n--- Key Business Insights ---")
print(f"1. Top category   : {cat_rev.index[0]} (${cat_rev.iloc[0]/1e6:.1f}M revenue)")
print(f"2. Top region     : {df.groupby('Region')['Sales'].sum().idxmax()}")
print(f"3. Best margin    : {cat_margin.index[0]} ({cat_margin.iloc[0]:.1f}%)")
print(f"4. Top sub-cat    : {top_sub.index[0]} (${top_sub.iloc[0]/1e6:.1f}M)")
print(f"5. Total profit   : ${df['Profit'].sum()/1e6:.1f}M on ${df['Sales'].sum()/1e6:.0f}M revenue")