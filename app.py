"""Q10: Streamlit dashboard. Run with: python -m streamlit run app.py"""
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Order Insights Dashboard", layout="wide")


@st.cache_data
def load_data():
    return pd.read_csv("data/orders_clean.csv", parse_dates=["order_date"])


df = load_data()

st.title("Order Insights Dashboard")

# Region filter
regions = sorted(df["region"].unique())
selected = st.sidebar.multiselect("Region", regions, default=regions)
filtered = df[df["region"].isin(selected)]

# KPI
col1, col2 = st.columns(2)
col1.metric("Total Orders", len(filtered))
col2.metric("Total Sales", f"{filtered['order_value'].sum():,.0f}")

# Sales chart
st.subheader("Sales by Region")
sales = filtered.groupby("region")["order_value"].sum()
st.bar_chart(sales)

# Filtered table
st.subheader("Filtered Data")
st.dataframe(filtered, width="stretch")
