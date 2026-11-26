"""Q8: Explore the cleaned data."""
import pandas as pd

df = pd.read_csv("data/orders_clean.csv", parse_dates=["order_date"])

print("order_value statistics")
print("Mean:  ", round(df["order_value"].mean(), 2))
print("Median:", round(df["order_value"].median(), 2))
print("Std:   ", round(df["order_value"].std(), 2))

print("\nSales by region:")
print(df.groupby("region")["order_value"].sum().sort_values(ascending=False))

print("\nCategory counts:")
print(df["category"].value_counts())

print("\nRegion vs category:")
print(pd.crosstab(df["region"], df["category"]))
