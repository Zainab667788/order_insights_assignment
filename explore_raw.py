"""Q2-Q3: Open the dataset and check data quality."""
import pandas as pd

df = pd.read_csv("data/orders_raw.csv")

# Q2: open the dataset
print("First five rows:")
print(df.head())
print("\nShape:", df.shape)
print("\nColumn names:", list(df.columns))
print("\nData types:")
print(df.dtypes)

# Q3: check data quality
print("\nMissing values per column:")
print(df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())
print("\nUnique values in region:", df["region"].unique())
print("Unique values in category:", df["category"].unique())
