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

from src.utils.logger import logger

# ------------------------------------------------
# Base Directories
# ------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

CLEANED_DATA_DIR = BASE_DIR / "data" / "cleaned"

PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"

REPORTS_DIR = BASE_DIR / "reports" / "analytics"

PROCESSED_DATA_DIR.mkdir(
    parents=True,
    exist_ok=True
)

REPORTS_DIR.mkdir(
    parents=True,
    exist_ok=True
)

# ------------------------------------------------
# Load Cleaned Datasets
# ------------------------------------------------

customers_df = pd.read_csv(
    CLEANED_DATA_DIR / "customers_cleaned.csv"
)

products_df = pd.read_csv(
    CLEANED_DATA_DIR / "products_cleaned.csv"
)

transactions_df = pd.read_csv(
    CLEANED_DATA_DIR / "transactions_cleaned.csv"
)

# ------------------------------------------------
# Print Dataset Shapes
# ------------------------------------------------

print("\nLoaded Datasets")

print(f"Customers Shape: {customers_df.shape}")

print(f"Products Shape: {products_df.shape}")

print(f"Transactions Shape: {transactions_df.shape}")

# ------------------------------------------------
# Remove Orphan Transactions
# ------------------------------------------------

valid_transactions_df = transactions_df[
    transactions_df["customer_id"].isin(
        customers_df["customer_id"]
    )
]

valid_transactions_df = valid_transactions_df[
    valid_transactions_df["product_id"].isin(
        products_df["product_id"]
    )
]

removed_records = (
    len(transactions_df)
    - len(valid_transactions_df)
)

print(
    f"\nRemoved {removed_records} "
    f"orphan transactions"
)

logger.info(
    f"Removed {removed_records} orphan transactions"
)

# ------------------------------------------------
# Create Master View
# ------------------------------------------------

print("\nCreating master dataset...")

# --------------------------------------------
# Join Transactions + Customers
# --------------------------------------------

master_df = valid_transactions_df.merge(

    customers_df,

    how="left",

    on="customer_id"
)

# --------------------------------------------
# Join Products
# --------------------------------------------

master_df = master_df.merge(

    products_df,

    how="left",

    on="product_id"
)

# ------------------------------------------------
# Revenue Calculation
# ------------------------------------------------

master_df["total_sales"] = (

    master_df["quantity"]

    * master_df["price"]
)

# ------------------------------------------------
# Convert Date Column
# ------------------------------------------------

master_df["date"] = pd.to_datetime(
    master_df["date"]
)

# ------------------------------------------------
# Create Additional Time Columns
# ------------------------------------------------

master_df["year"] = (
    master_df["date"].dt.year
)

master_df["month"] = (
    master_df["date"].dt.month
)

master_df["month_name"] = (
    master_df["date"].dt.month_name()
)

master_df["quarter"] = (
    master_df["date"].dt.quarter
)

# ------------------------------------------------
# Print Sample
# ------------------------------------------------

print("\nMaster Dataset Sample:")

print(master_df.head())

# ------------------------------------------------
# Dataset Information
# ------------------------------------------------

print("\nMaster Dataset Shape:")

print(master_df.shape)

print("\nMaster Dataset Columns:")

print(master_df.columns.tolist())

# ------------------------------------------------
# Save Master Dataset
# ------------------------------------------------

master_file = (
    PROCESSED_DATA_DIR /
    "master_sales_data.csv"
)

master_df.to_csv(
    master_file,
    index=False
)

print(
    f"\nSaved Master Dataset: "
    f"{master_file}"
)

logger.info(
    f"Master dataset created: "
    f"{master_file}"
)

# ------------------------------------------------
# Generate Join Audit Report
# ------------------------------------------------

join_report_file = (
    REPORTS_DIR /
    "master_join_report.txt"
)

with open(join_report_file, "w") as f:

    f.write("MASTER DATASET REPORT\n")

    f.write("=" * 50 + "\n\n")

    f.write(
        f"Customers Rows: "
        f"{len(customers_df)}\n"
    )

    f.write(
        f"Products Rows: "
        f"{len(products_df)}\n"
    )

    f.write(
        f"Transactions Rows: "
        f"{len(transactions_df)}\n"
    )

    f.write(
        f"Valid Transactions Rows: "
        f"{len(valid_transactions_df)}\n"
    )

    f.write(
        f"Removed Orphan Records: "
        f"{removed_records}\n"
    )

    f.write(
        f"Master Dataset Rows: "
        f"{len(master_df)}\n"
    )

    f.write(
        f"Master Dataset Columns: "
        f"{len(master_df.columns)}\n"
    )

print(
    f"\nSaved Join Report: "
    f"{join_report_file}"
)

print(
    "\nMaster View Creation Completed "
    "Successfully"
)