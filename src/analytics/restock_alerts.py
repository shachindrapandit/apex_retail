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
import numpy as np

from src.utils.logger import logger

# ------------------------------------------------
# Base Directories
# ------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

PROCESSED_DATA_DIR = (
    BASE_DIR / "data" / "processed"
)

REPORT_DIR = (
    BASE_DIR / "reports" / "inventory"
)

CHART_DIR = (
    REPORT_DIR / "charts"
)

REPORT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

CHART_DIR.mkdir(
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
# Calculate Active Sales Days
# ------------------------------------------------

dataset_days = (

    master_df["date"].max()

    - master_df["date"].min()

).days

# Prevent divide-by-zero
dataset_days = max(dataset_days, 1)

print(f"\nDataset Active Days: {dataset_days}")

# ------------------------------------------------
# Product Sales Aggregation
# ------------------------------------------------

inventory_df = (

    master_df

    .groupby(
        [
            "product_id",
            "product_name",
            "category",
            "stock"
        ]
    )

    .agg({

        "quantity": "sum",

        "total_sales": "sum"

    })

    .reset_index()
)

# ------------------------------------------------
# Rename Columns
# ------------------------------------------------

inventory_df.rename(

    columns={

        "quantity": "total_quantity_sold"

    },

    inplace=True
)

# ------------------------------------------------
# Sales Velocity Calculation
# ------------------------------------------------

inventory_df["daily_sales_velocity"] = (

    inventory_df["total_quantity_sold"]

    / dataset_days
)

# ------------------------------------------------
# Days Remaining
# ------------------------------------------------

inventory_df["days_remaining"] = np.where(

    inventory_df["daily_sales_velocity"] > 0,

    inventory_df["stock"]

    / inventory_df["daily_sales_velocity"],

    9999
)

# ------------------------------------------------
# Restock Risk Classification
# ------------------------------------------------

def classify_risk(days):

    if days <= 7:
        return "CRITICAL"

    elif days <= 15:
        return "HIGH"

    elif days <= 30:
        return "MEDIUM"

    else:
        return "LOW"


inventory_df["restock_risk"] = (

    inventory_df["days_remaining"]

    .apply(classify_risk)
)

# ------------------------------------------------
# Recommended Reorder Quantity
# ------------------------------------------------

inventory_df["recommended_restock_qty"] = (

    inventory_df["daily_sales_velocity"]

    * 30
).round(0)

# ------------------------------------------------
# Sort By Highest Risk
# ------------------------------------------------

inventory_df = inventory_df.sort_values(

    by=[

        "days_remaining"

    ]
)

# ------------------------------------------------
# Print Sample
# ------------------------------------------------

print("\nInventory Intelligence Sample")

print(

    inventory_df[

        [

            "product_name",

            "stock",

            "daily_sales_velocity",

            "days_remaining",

            "restock_risk"

        ]

    ].head(10)
)

# ------------------------------------------------
# Critical Alerts
# ------------------------------------------------

critical_alerts = inventory_df[

    inventory_df["restock_risk"]

    == "CRITICAL"
]

print(

    f"\nCritical Restock Alerts: "

    f"{len(critical_alerts)}"
)

# ------------------------------------------------
# Save Inventory Intelligence Dataset
# ------------------------------------------------

inventory_file = (

    PROCESSED_DATA_DIR /
    "inventory_intelligence.csv"
)

inventory_df.to_csv(

    inventory_file,

    index=False
)

print(

    f"\nSaved Inventory Intelligence: "

    f"{inventory_file}"
)

# ------------------------------------------------
# Save Critical Alerts
# ------------------------------------------------

critical_alert_file = (

    REPORT_DIR /
    "critical_restock_alerts.csv"
)

critical_alerts.to_csv(

    critical_alert_file,

    index=False
)

print(

    f"Saved Critical Alerts: "

    f"{critical_alert_file}"
)

# ------------------------------------------------
# Executive Inventory Report
# ------------------------------------------------

report_file = (

    REPORT_DIR /
    "inventory_summary_report.txt"
)

with open(report_file, "w") as f:

    f.write("INVENTORY INTELLIGENCE REPORT\n")

    f.write("=" * 50 + "\n\n")

    f.write(

        f"Total Products: "

        f"{len(inventory_df)}\n"
    )

    f.write(

        f"Critical Alerts: "

        f"{len(critical_alerts)}\n"
    )

    f.write(

        f"Average Days Remaining: "

        f"{inventory_df['days_remaining'].mean():.2f}\n"
    )

    f.write("\nRisk Distribution\n")

    f.write("-" * 30 + "\n")

    risk_counts = (

        inventory_df["restock_risk"]

        .value_counts()
    )

    for risk, count in risk_counts.items():

        f.write(f"{risk}: {count}\n")

print(

    f"Saved Inventory Report: "

    f"{report_file}"
)

# ------------------------------------------------
# Chart 1 — Risk Distribution
# ------------------------------------------------

risk_counts = (

    inventory_df["restock_risk"]

    .value_counts()
)

plt.figure(figsize=(8, 5))

plt.bar(

    risk_counts.index,

    risk_counts.values
)

plt.title("Restock Risk Distribution")

plt.xlabel("Risk Level")

plt.ylabel("Product Count")

risk_chart = (

    CHART_DIR /
    "risk_distribution.png"
)

plt.savefig(risk_chart)

plt.close()

print(f"Saved Chart: {risk_chart}")

# ------------------------------------------------
# Chart 2 — Top Fast Moving Products
# ------------------------------------------------

top_velocity = (

    inventory_df

    .sort_values(

        by="daily_sales_velocity",

        ascending=False
    )

    .head(10)
)

plt.figure(figsize=(12, 6))

plt.bar(

    top_velocity["product_name"],

    top_velocity["daily_sales_velocity"]
)

plt.title("Top Fast Moving Products")

plt.xlabel("Product")

plt.ylabel("Daily Sales Velocity")

plt.xticks(rotation=45)

velocity_chart = (

    CHART_DIR /
    "fast_moving_products.png"
)

plt.savefig(velocity_chart)

plt.close()

print(f"Saved Chart: {velocity_chart}")

# ------------------------------------------------
# Chart 3 — Days Remaining
# ------------------------------------------------

top_risk = (

    inventory_df

    .head(10)
)

plt.figure(figsize=(12, 6))

plt.bar(

    top_risk["product_name"],

    top_risk["days_remaining"]
)

plt.title("Lowest Days Remaining")

plt.xlabel("Product")

plt.ylabel("Days Remaining")

plt.xticks(rotation=45)

days_chart = (

    CHART_DIR /
    "days_remaining.png"
)

plt.savefig(days_chart)

plt.close()

print(f"Saved Chart: {days_chart}")

# ------------------------------------------------
# Logging
# ------------------------------------------------

logger.info(
    "Inventory intelligence completed"
)

print(
    "\nRestock Alert Engine Completed "
    "Successfully"
)