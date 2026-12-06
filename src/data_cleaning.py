
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "Online Retail.xlsx"


def load_data():
    return pd.read_excel(DATA_PATH)


def clean_data(df):
    df = df.copy()

    # Remove duplicate transactions
    df = df.drop_duplicates()

    # Remove records without customer IDs
    df = df.dropna(subset=["CustomerID"])

    # Remove cancelled orders
    df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

    # Keep valid sales transactions
    df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)].copy()

    # Convert data types
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["CustomerID"] = df["CustomerID"].astype(int)

    # Feature engineering
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]
    df["Year"] = df["InvoiceDate"].dt.year
    df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

    return df


if __name__ == "__main__":
    raw = load_data()
    cleaned = clean_data(raw)

    print(f"Original records: {len(raw):,}")
    print(f"Cleaned records: {len(cleaned):,}")
    print(f"Removed records: {len(raw) - len(cleaned):,}")
    print(f"Total revenue: £{cleaned['Revenue'].sum():,.2f}")

    cleaned.to_csv(ROOT / "data" / "cleaned_retail.csv", index=False)
    print("Cleaned dataset saved successfully.")
