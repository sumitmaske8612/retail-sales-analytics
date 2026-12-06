
import streamlit as st
import pandas as pd

from src.analytics import (
    load_cleaned_data,
    calculate_kpis,
    monthly_sales,
    top_products,
    country_sales,
    top_customers
)

st.set_page_config(
    page_title="Retail Sales Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("Retail Sales Analytics Dashboard")
st.caption("Business Intelligence | Python · SQL · Streamlit")


@st.cache_data
def get_data():
    return load_cleaned_data()


df = get_data()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

countries = sorted(df["Country"].unique())

select_all = st.sidebar.checkbox("All countries", value=True)

if select_all:
    selected_countries = countries
else:
    selected_countries = st.sidebar.multiselect(
        "Select countries",
        countries,
        default=["United Kingdom"]
    )

date_range = st.sidebar.date_input(
    "Date range",
    value=(
        df["InvoiceDate"].min().date(),
        df["InvoiceDate"].max().date()
    ),
    min_value=df["InvoiceDate"].min().date(),
    max_value=df["InvoiceDate"].max().date()
)

if len(date_range) != 2:
    st.info("Please select a complete date range.")
    st.stop()

start_date, end_date = date_range

filtered = df[
    (df["Country"].isin(selected_countries))
    & (df["InvoiceDate"].dt.date >= start_date)
    & (df["InvoiceDate"].dt.date <= end_date)
].copy()

if filtered.empty:
    st.warning("No transactions match your filters.")
    st.stop()


@st.cache_data
def get_analytics(data):
    return (
        calculate_kpis(data),
        monthly_sales(data),
        top_products(data),
        country_sales(data),
        top_customers(data)
    )


kpis, monthly, products, regions, customers = get_analytics(filtered)

# KPI cards
st.subheader("Business Overview")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Sales Revenue", f"£{kpis['revenue']:,.0f}")
c2.metric("Orders", f"{kpis['orders']:,}")
c3.metric("Customers", f"{kpis['customers']:,}")
c4.metric("Units Sold", f"{kpis['units_sold']:,}")
c5.metric("Average Order", f"£{kpis['average_order_value']:,.2f}")

st.divider()

# Dashboard tabs
overview, product_tab, region_tab, customer_tab, data_tab = st.tabs([
    "Sales Overview",
    "Product Analysis",
    "Geographic Analysis",
    "Customer Analysis",
    "Data Explorer"
])

with overview:
    st.subheader("Monthly Revenue Trend")
    st.line_chart(monthly.set_index("Month")["Revenue"])

    st.subheader("Monthly Order Volume")
    st.bar_chart(monthly.set_index("Month")["Orders"])

    st.caption(
        "Revenue represents retained positive sales, "
        "excluding cancelled orders, returns and "
        "transactions without customer IDs."
    )

with product_tab:
    st.subheader("Top 10 Product Codes by Revenue")
    st.bar_chart(
        products.set_index("Description")["Revenue"],
        horizontal=True
    )
    st.dataframe(products, hide_index=True)
    st.caption(
        "Product codes may include postage and manual charges."
    )

with region_tab:
    st.subheader("Revenue by Country")
    st.bar_chart(
        regions.head(15).set_index("Country")["Revenue"],
        horizontal=True
    )
    st.dataframe(regions, hide_index=True)

with customer_tab:
    st.subheader("Top 10 Customers")
    customers = customers.copy()
    customers["CustomerID"] = customers["CustomerID"].astype(str)

    st.bar_chart(
        customers.set_index("CustomerID")["Revenue"],
        horizontal=True
    )
    st.dataframe(customers, hide_index=True)

with data_tab:
    st.subheader("Transaction Explorer")
    st.write(f"Matching records: {len(filtered):,}")
    st.dataframe(filtered.head(1000), hide_index=True)

    st.download_button(
        "Download Filtered Data",
        filtered.to_csv(index=False),
        file_name="filtered_retail_sales.csv",
        mime="text/csv"
    )

st.divider()

st.caption(
    "Developed by Sumit Maske | "
    "Dataset: UCI Online Retail | "
    "Python, Pandas, SQLite and Streamlit"
)
