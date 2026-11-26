"""Q9: Draw three charts and save them as PNG files."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv("data/orders_clean.csv", parse_dates=["order_date"])
Path("output").mkdir(exist_ok=True)
sns.set_theme(style="whitegrid")

# 1. Histogram of order values
plt.figure(figsize=(8, 5))
sns.histplot(df["order_value"], bins=20)
plt.title("Distribution of Order Values")
plt.xlabel("Order Value")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("output/histogram_order_value.png", dpi=150)
plt.close()

# 2. Bar chart of sales by region
sales = df.groupby("region", as_index=False)["order_value"].sum()
plt.figure(figsize=(8, 5))
sns.barplot(data=sales, x="region", y="order_value")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("output/bar_sales_by_region.png", dpi=150)
plt.close()

# 3. Scatter plot of order value vs delivery days
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df.dropna(subset=["delivery_days"]), x="delivery_days", y="order_value")
plt.title("Order Value vs Delivery Days")
plt.xlabel("Delivery Days")
plt.ylabel("Order Value")
plt.tight_layout()
plt.savefig("output/scatter_value_vs_delivery.png", dpi=150)
plt.close()

print("Saved 3 charts to output/")
