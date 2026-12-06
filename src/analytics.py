
import sqlite3
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_cleaned_data():
    return pd.read_csv(
        ROOT / "data" / "cleaned_retail.csv",
        parse_dates=["InvoiceDate"]
    )


def run_query(df, query):
    with sqlite3.connect(":memory:") as conn:
        df.to_sql("sales", conn, index=False, if_exists="replace")
        return pd.read_sql_query(query, conn)


def calculate_kpis(df):
    return {
        "revenue": df["Revenue"].sum(),
        "orders": df["InvoiceNo"].nunique(),
        "customers": df["CustomerID"].nunique(),
        "units_sold": df["Quantity"].sum(),
        "average_order_value": (
            df["Revenue"].sum() / df["InvoiceNo"].nunique()
            if df["InvoiceNo"].nunique() else 0
        )
    }


def monthly_sales(df):
    return run_query(df, """
        SELECT Month,
               SUM(Revenue) AS Revenue,
               COUNT(DISTINCT InvoiceNo) AS Orders
        FROM sales
        GROUP BY Month
        ORDER BY Month
    """)


def top_products(df):
    return run_query(df, """
        SELECT StockCode,
               MAX(Description) AS Description,
               SUM(Revenue) AS Revenue,
               SUM(Quantity) AS Units
        FROM sales
        GROUP BY StockCode
        ORDER BY Revenue DESC
        LIMIT 10
    """)


def country_sales(df):
    return run_query(df, """
        SELECT Country,
               SUM(Revenue) AS Revenue,
               COUNT(DISTINCT CustomerID) AS Customers
        FROM sales
        GROUP BY Country
        ORDER BY Revenue DESC
    """)


def top_customers(df):
    return run_query(df, """
        SELECT CustomerID,
               SUM(Revenue) AS Revenue,
               COUNT(DISTINCT InvoiceNo) AS Orders
        FROM sales
        GROUP BY CustomerID
        ORDER BY Revenue DESC
        LIMIT 10
    """)


if __name__ == "__main__":
    df = load_cleaned_data()

    print("\nBUSINESS KPIs")
    for key, value in calculate_kpis(df).items():
        print(f"{key}: {value:,.2f}")

    print("\nMONTHLY SALES")
    print(monthly_sales(df))

    print("\nTOP PRODUCTS")
    print(top_products(df))

    print("\nTOP COUNTRIES")
    print(country_sales(df).head(10))

    print("\nTOP CUSTOMERS")
    print(top_customers(df))
