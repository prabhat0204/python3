import pandas as pd
import numpy as np

# Step 1: Import data
sales = pd.read_csv("/data/sales_data.csv")

# Step 2: Data transformation
sales['revenue'] = sales['revenue'].fillna(0)  # Convert missing revenue to 0
# Avoid division by zero
sales['profit_margin'] = np.where(
    sales['revenue'] != 0,
    (sales['revenue'] - sales['cost']) / sales['revenue'],
    0
)

# Step 3: Summary statistics by region
sales_summary = sales.groupby('region').agg(
    revenue_count=('revenue', 'count'),
    revenue_mean=('revenue', 'mean'),
    revenue_sum=('revenue', 'sum'),
    cost_count=('cost', 'count'),
    cost_mean=('cost', 'mean'),
    cost_sum=('cost', 'sum'),
    profit_margin_count=('profit_margin', 'count'),
    profit_margin_mean=('profit_margin', 'mean'),
    profit_margin_sum=('profit_margin', 'sum')
).reset_index()

# Step 4: Export summary results
sales_summary.to_csv("/data/sales_summary.csv", index=False)

print("Summary saved to /data/sales_summary.csv")
