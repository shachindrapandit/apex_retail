import sys
from pathlib import Path

# ------------------------------------------------
# Add Project Root
# ------------------------------------------------

sys.path.append(str(Path(__file__).resolve().parents[2]))

# ------------------------------------------------
# Imports
# ------------------------------------------------

import pandas as pd

from src.utils.logger import logger

# ------------------------------------------------
# Base Directories
# ------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

PROCESSED_DATA_DIR = (
    BASE_DIR / "data" / "processed"
)

REPORT_DIR = (
    BASE_DIR / "reports" / "executive"
)

REPORT_DIR.mkdir(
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
# Convert Date
# ------------------------------------------------

master_df["date"] = pd.to_datetime(
    master_df["date"]
)

# ------------------------------------------------
# REQUIREMENT 1
# Unified Integrated Dataset
# ------------------------------------------------

print("\nRequirement 1 Completed")

print(
    "Unified dataset loaded successfully"
)

print(master_df.shape)

# ------------------------------------------------
# REQUIREMENT 2
# Financial Value Calculation
# ------------------------------------------------

total_revenue = (
    master_df["total_sales"].sum()
)

print("\nRequirement 2 Completed")

print(f"Total Revenue: {total_revenue:.2f}")

# ------------------------------------------------
# REQUIREMENT 3
# Multi-Year Growth Trend
# ------------------------------------------------

# ------------------------------------------------
# REQUIREMENT 3
# Multi-Year Growth Trend
# ------------------------------------------------

master_df["year"] = (
    master_df["date"].dt.year
)

master_df["month_name"] = (
    master_df["date"].dt.month_name()
)

# Yearly Revenue

yearly_revenue = (

    master_df

    .groupby("year")["total_sales"]

    .sum()

    .reset_index()
)

# Best Performing Year

best_year = yearly_revenue.loc[
    yearly_revenue["total_sales"].idxmax()
]

# Monthly Activity

monthly_activity = (

    master_df

    .groupby("month_name")["transaction_id"]

    .count()

    .reset_index()

    .rename(
        columns={
            "transaction_id":
            "transaction_count"
        }
    )
)

peak_month = monthly_activity.loc[
    monthly_activity[
        "transaction_count"
    ].idxmax()
]

print("\nRequirement 3 Completed")


# ------------------------------------------------
# REQUIREMENT 4
# Strategic Market Profiling
# ------------------------------------------------

# Top 5 Customers

top_customers = (

    master_df

    .groupby(
        [
            "customer_id",
            "customer_name"
        ]
    )["total_sales"]

    .sum()

    .reset_index()

    .sort_values(
        "total_sales",
        ascending=False
    )

    .head(5)
)

# Top 3 Cities

top_cities = (

    master_df

    .groupby("city")["total_sales"]

    .sum()

    .reset_index()

    .sort_values(
        "total_sales",
        ascending=False
    )

    .head(3)
)

# Top Category

top_category = (

    master_df

    .groupby("category")["total_sales"]

    .sum()

    .reset_index()

    .sort_values(
        "total_sales",
        ascending=False
    )

    .head(1)
)

print("\nRequirement 4 Completed")

# ------------------------------------------------
# REQUIREMENT 5
# Inventory Red Flag
# ------------------------------------------------

inventory_df = (

    master_df

    .groupby(
        [
            "product_id",
            "product_name",
            "stock"
        ]
    )["quantity"]

    .sum()

    .reset_index()
)

inventory_df.rename(

    columns={
        "quantity":
        "units_sold"
    },

    inplace=True
)

red_flag_products = inventory_df[

    (inventory_df["units_sold"] > 5)

    &

    (inventory_df["stock"] < 10)
]

print("\nRequirement 5 Completed")

print(
    f"Critical Products: "
    f"{len(red_flag_products)}"
)

# ------------------------------------------------
# REQUIREMENT 6
# Executive Summary Report
# ------------------------------------------------

report_file = (
    REPORT_DIR /
    "Retail_Executive_Summary.txt"
)

with open(report_file, "w") as f:

    f.write(
        "RETAIL EXECUTIVE SUMMARY\n"
    )

    f.write("=" * 70 + "\n\n")

    # --------------------------------------------
    # Executive KPIs
    # --------------------------------------------

    f.write("1. EXECUTIVE KPIs\n")

    f.write("-" * 40 + "\n")

    f.write(
        f"Total Revenue: "
        f"${total_revenue:,.2f}\n"
    )

    f.write(
        f"Total Transactions: "
        f"{len(master_df)}\n"
    )

    f.write(
        f"Total Customers: "
        f"{master_df['customer_id'].nunique()}\n"
    )

    f.write(
        f"Total Products: "
        f"{master_df['product_id'].nunique()}\n\n"
    )

    # --------------------------------------------
    # Yearly Growth
    # --------------------------------------------

    f.write(
        "2. MULTI-YEAR REVENUE PERFORMANCE\n"
    )

    f.write("-" * 40 + "\n")

    for _, row in yearly_revenue.iterrows():

        f.write(
            f"Year "
            f"{row['year']}: "
            f"${row['total_sales']:,.2f}\n"
        )

    f.write(
        f"\nBest Performing Year: "
        f"{best_year['year']}\n\n"
    )

    # --------------------------------------------
    # Peak Activity Month
    # --------------------------------------------

    f.write(
        "3. CUSTOMER ACTIVITY TRENDS\n"
    )

    f.write("-" * 40 + "\n")

    f.write(
        f"Highest Customer Activity Month: "
        f"{peak_month['month_name']}\n\n"
    )

    # --------------------------------------------
    # Power Users
    # --------------------------------------------

    f.write(
        "4. TOP 5 POWER USERS\n"
    )

    f.write("-" * 40 + "\n")

    for _, row in top_customers.iterrows():

        f.write(
            f"{row['customer_name']} "
            f"-> "
            f"${row['total_sales']:,.2f}\n"
        )

    f.write("\n")

    # --------------------------------------------
    # Regional Hubs
    # --------------------------------------------

    f.write(
        "5. TOP REGIONAL HUBS\n"
    )

    f.write("-" * 40 + "\n")

    for _, row in top_cities.iterrows():

        f.write(
            f"{row['city']} "
            f"-> "
            f"${row['total_sales']:,.2f}\n"
        )

    f.write("\n")

    # --------------------------------------------
    # Sector Leader
    # --------------------------------------------

    f.write(
        "6. SECTOR LEADER\n"
    )

    f.write("-" * 40 + "\n")

    top_sector = top_category.iloc[0]

    f.write(
        f"{top_sector['category']} "
        f"-> "
        f"${top_sector['total_sales']:,.2f}\n\n"
    )

    # --------------------------------------------
    # Critical Inventory Alerts
    # --------------------------------------------

    f.write(
        "7. CRITICAL INVENTORY ALERTS\n"
    )

    f.write("-" * 40 + "\n")

    if len(red_flag_products) == 0:

        f.write(
            "No critical inventory alerts\n"
        )

    else:

        for _, row in red_flag_products.iterrows():

            f.write(
                f"{row['product_name']} | "
                f"Units Sold: {row['units_sold']} | "
                f"Stock Left: {row['stock']}\n"
            )

logger.info(
    "Executive Summary Report Generated"
)

print(
    f"\nExecutive Report Generated:\n"
)

print(report_file)