import streamlit as st
import pandas as pd

st.title("Olist E-commerce Dashboard")
st.write("A simple dashboard showing key business metrics")

# ---- Load data ----
revenue_df = pd.read_csv("monthly_revenue.csv")
products_df = pd.read_csv("top_products.csv")
reviews_df = pd.read_csv("review_scores.csv")

# ---- Top metrics ----
total_revenue = revenue_df["total_revenue"].sum()
total_orders = revenue_df["total_orders"].sum()
avg_review = (reviews_df["review_score"] * reviews_df["review_count"]).sum() / reviews_df["review_count"].sum()

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue (BRL)", f"{total_revenue:,.0f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Avg Review Score", f"{avg_review:.2f} / 5.0")

# ---- Monthly revenue chart ----
st.subheader("Monthly Revenue Over Time")
st.line_chart(revenue_df.set_index("month")["total_revenue"])

# ---- Top products chart ----
st.subheader("Top 10 Product Categories by Sales")
st.bar_chart(products_df.set_index("category")["total_sales"])

# ---- Review score distribution ----
st.subheader("Customer Review Score Distribution")
st.bar_chart(reviews_df.set_index("review_score")["review_count"])

# ---- Raw data tables (optional, collapsible) ----
with st.expander("View Raw Data"):
    st.write("Monthly Revenue")
    st.dataframe(revenue_df)
    st.write("Top Products")
    st.dataframe(products_df)
    st.write("Review Scores")
    st.dataframe(reviews_df)