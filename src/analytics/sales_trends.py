import sys
from pathlib import Path

# ------------------------------------------------
# Add Project Root To Python Path
# ------------------------------------------------

sys.path.append(str(Path(__file__).resolve().parents[2]))

# ------------------------------------------------
# Imports
# ------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt

from src.utils.logger import logger

# ------------------------------------------------
# Base Directories
# ------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

PROCESSED_DATA_DIR = (
    BASE_DIR / "data" / "processed"
)

TREND_REPORT_DIR = (
    BASE_DIR / "reports" / "trends" / "reports"
)

TREND_CHART_DIR = (
    BASE_DIR / "reports" / "trends" / "charts"
)

TREND_REPORT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

TREND_CHART_DIR.mkdir(
    parents=True,
    exist_ok=True
)

# ------------------------------------------------
# Load Master Dataset
# ------------------------------------------------

master_df = pd.read_csv(
    PROCESSED_DATA_DIR /
    "master_sales_data.csv"
)

# ------------------------------------------------
# Convert Date Column
# ------------------------------------------------

master_df["date"] = pd.to_datetime(
    master_df["date"]
)

print("\nMaster Dataset Loaded")

print(master_df.shape)

# ------------------------------------------------
# KPI Calculations
# ------------------------------------------------

total_sales = master_df["total_sales"].sum()

total_transactions = len(master_df)

total_customers = (
    master_df["customer_id"]
    .nunique()
)

total_products = (
    master_df["product_id"]
    .nunique()
)

avg_order_value = (
    total_sales / total_transactions
)

# ------------------------------------------------
# Monthly Sales Trends
# ------------------------------------------------

monthly_sales = (

    master_df

    .groupby(
        ["year", "month", "month_name"]
    )["total_sales"]

    .sum()

    .reset_index()

    .sort_values(
        ["year", "month"]
    )
)

print("\nMonthly Sales Trends")

print(monthly_sales.head())

# ------------------------------------------------
# Yearly Sales Trends
# ------------------------------------------------

yearly_sales = (

    master_df

    .groupby("year")["total_sales"]

    .sum()

    .reset_index()
)

print("\nYearly Sales Trends")

print(yearly_sales)

# ------------------------------------------------
# Category Performance
# ------------------------------------------------

category_sales = (

    master_df

    .groupby("category")["total_sales"]

    .sum()

    .reset_index()

    .sort_values(
        "total_sales",
        ascending=False
    )
)

print("\nCategory Performance")

print(category_sales)

# ------------------------------------------------
# City Performance
# ------------------------------------------------

city_sales = (

    master_df

    .groupby("city")["total_sales"]

    .sum()

    .reset_index()

    .sort_values(
        "total_sales",
        ascending=False
    )
)

print("\nCity Performance")

print(city_sales.head())

# ------------------------------------------------
# Top Products
# ------------------------------------------------

top_products = (

    master_df

    .groupby("product_name")["total_sales"]

    .sum()

    .reset_index()

    .sort_values(
        "total_sales",
        ascending=False
    )

    .head(10)
)

print("\nTop Products")

print(top_products)

# ------------------------------------------------
# Seasonal Analysis
# ------------------------------------------------

seasonal_sales = (

    master_df

    .groupby("month_name")["total_sales"]

    .sum()

    .reset_index()
)

print("\nSeasonal Sales")

print(seasonal_sales)

# ------------------------------------------------
# Save Reports
# ------------------------------------------------

monthly_sales.to_csv(

    TREND_REPORT_DIR /
    "monthly_sales_trends.csv",

    index=False
)

yearly_sales.to_csv(

    TREND_REPORT_DIR /
    "yearly_sales_trends.csv",

    index=False
)

category_sales.to_csv(

    TREND_REPORT_DIR /
    "category_sales.csv",

    index=False
)

city_sales.to_csv(

    TREND_REPORT_DIR /
    "city_sales.csv",

    index=False
)

top_products.to_csv(

    TREND_REPORT_DIR /
    "top_products.csv",

    index=False
)

# ------------------------------------------------
# Executive KPI Report
# ------------------------------------------------

kpi_report_file = (

    TREND_REPORT_DIR /
    "executive_kpi_report.txt"
)

with open(kpi_report_file, "w") as f:

    f.write("EXECUTIVE KPI REPORT\n")

    f.write("=" * 50 + "\n\n")

    f.write(
        f"Total Sales: "
        f"{total_sales:.2f}\n"
    )

    f.write(
        f"Total Transactions: "
        f"{total_transactions}\n"
    )

    f.write(
        f"Total Customers: "
        f"{total_customers}\n"
    )

    f.write(
        f"Total Products: "
        f"{total_products}\n"
    )

    f.write(
        f"Average Order Value: "
        f"{avg_order_value:.2f}\n"
    )

print(
    f"\nSaved KPI Report: "
    f"{kpi_report_file}"
)

# ------------------------------------------------
# Monthly Sales Trend Chart
# ------------------------------------------------

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales.index,
    monthly_sales["total_sales"],
    marker="o"
)

plt.title("Monthly Sales Trends")

plt.xlabel("Month Index")

plt.ylabel("Total Sales")

plt.grid(True)

monthly_chart_file = (

    TREND_CHART_DIR /
    "monthly_sales_trend.png"
)

plt.savefig(monthly_chart_file)

plt.close()

print(
    f"Saved Chart: "
    f"{monthly_chart_file}"
)

# ------------------------------------------------
# Category Sales Chart
# ------------------------------------------------

plt.figure(figsize=(10, 6))

plt.bar(
    category_sales["category"],
    category_sales["total_sales"]
)

plt.title("Category Sales")

plt.xlabel("Category")

plt.ylabel("Total Sales")

plt.xticks(rotation=45)

category_chart_file = (

    TREND_CHART_DIR /
    "category_sales.png"
)

plt.savefig(category_chart_file)

plt.close()

print(
    f"Saved Chart: "
    f"{category_chart_file}"
)

# ------------------------------------------------
# Top Products Chart
# ------------------------------------------------

plt.figure(figsize=(12, 6))

plt.bar(
    top_products["product_name"],
    top_products["total_sales"]
)

plt.title("Top Products")

plt.xlabel("Product")

plt.ylabel("Total Sales")

plt.xticks(rotation=45)

top_products_chart = (

    TREND_CHART_DIR /
    "top_products.png"
)

plt.savefig(top_products_chart)

plt.close()

print(
    f"Saved Chart: "
    f"{top_products_chart}"
)

# ------------------------------------------------
# Logging
# ------------------------------------------------

logger.info(
    "Sales trend analytics completed"
)

print(
    "\nAnalytics Engine Completed Successfully"
)