# retail-sales-analytics


# Retail Sales Analytics Dashboard

An interactive business intelligence dashboard built using Python, SQL and Streamlit to analyze real-world retail transactions and identify sales trends, customer behavior and geographic performance.

## Key Results

- Processed 541,909 original transaction records.
- Retained 392,692 records after data cleaning.
- Analyzed £8.89 million in positive sales revenue.
- Identified 18,532 orders and 4,338 unique customers.
- Calculated an average order value of £479.56.

## Features

- Automated data cleaning and preprocessing
- SQL-based business analytics
- Interactive country and date filters
- Monthly sales and order trends
- Product performance analysis
- Geographic revenue analysis
- Customer segmentation by sales contribution
- Filtered CSV export

## Technology Stack

Python, Pandas, NumPy, SQLite, Streamlit, Git and GitHub.

## Key Business Insights

- The United Kingdom accounts for approximately 82% of retained sales revenue.
- November 2011 recorded the highest monthly revenue at £1.16 million.
- Total retained sales volume exceeded 5.15 million units.

## Run Locally

Clone the repository and install dependencies:

```bash
git clone https://github.com/sumitmaske8612/retail-sales-analytics.git
cd retail-sales-analytics
python -m pip install -r requirements.txt
```

Download the Online Retail dataset from UCI and place
Online Retail.xlsx inside the data directory.

```bash
mkdir -p data
python src/data_cleaning.py
python src/analytics.py
streamlit run app.py
```

## Dataset

[UCI Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail)

## Limitations

- Revenue excludes cancelled orders, returns and records without customer IDs.
- December 2011 contains partial-month data.
- Product codes include some non-merchandise charges.
- The application currently runs locally.

## Author

Sumit Maske
MS Data Science, Indiana University Bloomington
