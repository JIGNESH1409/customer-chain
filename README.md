# Project 03: Customer Churn / Sales Trend Analysis

End-to-end e-commerce sales trend and customer value analysis using **Python**, **Pandas**, **NumPy**, and **Matplotlib**.

## Data Source Note
This project uses a **generated (simulated) dataset** (`ecommerce_orders_simulated.csv`) with 2,000 orders across 300 customers in 2025, seeded with `np.random.default_rng(42)` for reproducibility.

## Requirements Covered
- **Feature Engineering & Date Extraction:** Extracted `month`, `weekday`, and `quarter` features from `order_date`.
- **Pivot Tables & Trend Calculations:** Computed monthly revenue, month-over-month percentage growth (`pct_change()`), category aggregations (`groupby`), and a `month × category` pivot table.
- **Pareto (80/20) Customer Analysis:** Calculated total spend per customer and revenue share for the top 10% and top 20% of customers.
- **Visualization:** Generated `monthly_revenue_trend.png` highlighting the best and worst revenue months.

## Context
A simulated e-commerce business processed **2,000 orders** from **300 customers** during 2025, generating **$2,404,233.29** in total revenue across four categories: Fashion, Electronics, Home, and Books. Management needs to understand which months and categories drive revenue, identify top customers, and decide where to focus retention and marketing efforts.

## Key Findings
- **Best Month:** February 2025 (**$232,027.20**)
- **Worst Month:** August 2025 (**$179,783.75**)
- **Top Categories by Revenue:**
  - **Fashion:** $853,984.93 (700 orders, $1,219.98 avg)
  - **Electronics:** $722,645.53 (621 orders, $1,163.68 avg)
  - **Home:** $464,114.66 (381 orders, $1,218.15 avg)
  - **Books:** $363,488.17 (298 orders, $1,219.76 avg)
- **Customer Concentration (Pareto Check):**
  - Top **10%** (30 customers) generate **18.94%** ($455,331.97) of total revenue.
  - Top **20%** (60 customers) generate **33.88%** ($814,653.97) of total revenue.

## Recommendations
1. **Run a targeted loyalty program for the top 10% of customers**, who contribute **$455,331.97 (18.94%)** of revenue, offering early access and exclusive perks to prevent churn.
2. **Launch mid-year promotional campaigns in August** to lift the annual trough (**$179,783.75**, which is 22.5% below February's peak of **$232,027.20**).
3. **Prioritize cross-selling in Fashion and Electronics**, which together drive **$1,576,630.46 (65.6%)** of total revenue, while raising Electronics' average order value (**$1,163.68**, lowest among the four categories) through product bundles.

## Next Steps
- Track monthly cohort retention and churn on real transaction data once available.
- Segment customers using RFM (Recency, Frequency, Monetary) scoring for automated email campaigns.

## How to Run
```bash
pip install pandas numpy matplotlib
python sales_trend_analysis.py
