import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. Generate Realistic Simulated E-Commerce Sales Dataset
# ---------------------------------------------------------
rng = np.random.default_rng(42)
n = 2000

orders = pd.DataFrame({
    "order_id": np.arange(10001, 10001 + n),
    "order_date": pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D"),
    "customer_id": rng.integers(1, 301, n),
    "category": rng.choice(
        ["Electronics", "Fashion", "Home", "Books"],
        size=n,
        p=[0.30, 0.35, 0.20, 0.15],
    ),
    "amount": rng.gamma(shape=2.0, scale=600.0, size=n).round(2),
})

# Data Quality Check
print("Shape:", orders.shape)
print("\nMissing values:\n", orders.isnull().sum())
print("\nDuplicate rows:", orders.duplicated().sum())

# ---------------------------------------------------------
# 2. Feature Engineering & Date Extraction
# ---------------------------------------------------------
orders["order_date"] = pd.to_datetime(orders["order_date"])
orders["month"] = orders["order_date"].dt.to_period("M")
orders["weekday"] = orders["order_date"].dt.day_name()
orders["quarter"] = orders["order_date"].dt.to_period("Q")

# ---------------------------------------------------------
# 3. Monthly Revenue Trend & MoM Growth
# ---------------------------------------------------------
monthly = orders.groupby("month")["amount"].sum()
mom_growth = (monthly.pct_change() * 100).round(2)

print("\n--- Monthly Revenue & MoM Growth (%) ---")
print(pd.DataFrame({"Revenue": monthly.round(2), "MoM_Growth_%": mom_growth}))
print(f"\nBest month: {monthly.idxmax()} (${monthly.max():,.2f})")
print(f"Worst month: {monthly.idxmin()} (${monthly.min():,.2f})")

# Plot Monthly Revenue Trend
plt.figure(figsize=(11, 5.5))
months_str = monthly.index.astype(str)
plt.plot(months_str, monthly.values, marker="o", linewidth=2.2, color="#1f77b4", label="Monthly Revenue")

best_idx = list(monthly.index).index(monthly.idxmax())
worst_idx = list(monthly.index).index(monthly.idxmin())

plt.scatter([months_str[best_idx]], [monthly.max()], color="#2ca02c", s=120, zorder=5, label=f"Best: {monthly.idxmax()} (${monthly.max():,.0f})")
plt.scatter([months_str[worst_idx]], [monthly.min()], color="#d62728", s=120, zorder=5, label=f"Worst: {monthly.idxmin()} (${monthly.min():,.0f})")

plt.title("Monthly E-Commerce Revenue Trend (2025)", fontsize=14, fontweight="bold")
plt.xlabel("Month", fontsize=11)
plt.ylabel("Total Revenue (USD)", fontsize=11)
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.legend(frameon=True)
plt.tight_layout()
plt.savefig("monthly_revenue_trend.png", dpi=150)

# ---------------------------------------------------------
# 4. Category Performance & Pivot Table
# ---------------------------------------------------------
by_category = (
    orders.groupby("category")["amount"]
    .agg(total_revenue="sum", avg_order_value="mean", order_count="count")
    .sort_values("total_revenue", ascending=False)
    .round(2)
)
print("\n--- Category Summary ---")
print(by_category)

pivot_month_cat = pd.pivot_table(
    orders,
    values="amount",
    index="month",
    columns="category",
    aggfunc="sum",
    fill_value=0,
).round(2)
print("\n--- Pivot Table: Monthly Revenue by Category ---")
print(pivot_month_cat)

# ---------------------------------------------------------
# 5. Customer Spend & Pareto (80/20) Analysis
# ---------------------------------------------------------
spend_per_customer = orders.groupby("customer_id")["amount"].sum().sort_values(ascending=False)
total_revenue = spend_per_customer.sum()

top_10_count = max(1, int(len(spend_per_customer) * 0.10))
top_10_share = (spend_per_customer.head(top_10_count).sum() / total_revenue) * 100

top_20_count = max(1, int(len(spend_per_customer) * 0.20))
top_20_share = (spend_per_customer.head(top_20_count).sum() / total_revenue) * 100

print(f"\nTotal Customers: {len(spend_per_customer)}")
print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Top 10% of customers ({top_10_count}) generate {top_10_share:.2f}% of revenue")
print(f"Top 20% of customers ({top_20_count}) generate {top_20_share:.2f}% of revenue")

orders.to_csv("ecommerce_orders_simulated.csv", index=False)
print("\nSaved 'monthly_revenue_trend.png' and 'ecommerce_orders_simulated.csv'.")
