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

# ------------------------------------------------
# Base Directories
# ------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

CLEANED_DATA_DIR = (
    BASE_DIR / "data" / "cleaned"
)

AUDIT_DIR = (
    BASE_DIR / "reports" / "audit"
)

AUDIT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

# ------------------------------------------------
# Load Datasets
# ------------------------------------------------

customers_df = pd.read_csv(
    CLEANED_DATA_DIR /
    "customers_cleaned.csv"
)

products_df = pd.read_csv(
    CLEANED_DATA_DIR /
    "products_cleaned.csv"
)

transactions_df = pd.read_csv(
    CLEANED_DATA_DIR /
    "transactions_cleaned.csv"
)

# ------------------------------------------------
# Dataset Summary
# ------------------------------------------------

dataset_summary = {

    "Customers": {
        "rows": len(customers_df),
        "columns": len(customers_df.columns)
    },

    "Products": {
        "rows": len(products_df),
        "columns": len(products_df.columns)
    },

    "Transactions": {
        "rows": len(transactions_df),
        "columns": len(transactions_df.columns)
    }
}

# ------------------------------------------------
# Missing Value Analysis
# ------------------------------------------------

missing_analysis = {

    "Customers":
        customers_df.isnull().sum(),

    "Products":
        products_df.isnull().sum(),

    "Transactions":
        transactions_df.isnull().sum()
}

# ------------------------------------------------
# Duplicate Analysis
# ------------------------------------------------

duplicate_analysis = {

    "Customers":
        customers_df.duplicated().sum(),

    "Products":
        products_df.duplicated().sum(),

    "Transactions":
        transactions_df.duplicated().sum()
}

# ------------------------------------------------
# Negative Value Analysis
# ------------------------------------------------

negative_stock = len(

    products_df[
        products_df["stock"] < 0
    ]
)

negative_price = len(

    products_df[
        products_df["price"] < 0
    ]
)

invalid_quantity = len(

    transactions_df[
        transactions_df["quantity"] <= 0
    ]
)

# ------------------------------------------------
# Referential Integrity
# ------------------------------------------------

invalid_customers = len(

    transactions_df[
        ~transactions_df["customer_id"].isin(
            customers_df["customer_id"]
        )
    ]
)

invalid_products = len(

    transactions_df[
        ~transactions_df["product_id"].isin(
            products_df["product_id"]
        )
    ]
)

# ------------------------------------------------
# Generate Report
# ------------------------------------------------

report_file = (
    AUDIT_DIR /
    "Formal_Data_Audit_Report.md"
)

with open(report_file, "w") as f:

    # ------------------------------------------------
    # Title
    # ------------------------------------------------

    f.write(
        "# Retail Data Audit Report\n\n"
    )

    f.write(
        "## Executive Summary\n\n"
    )

    f.write(
        "This report documents the "
        "data quality assessment, "
        "validation checks, "
        "data cleaning activities, "
        "and integrity verification "
        "performed on the retail "
        "analytics datasets.\n\n"
    )

    # ------------------------------------------------
    # Data Sources
    # ------------------------------------------------

    f.write(
        "## Data Sources\n\n"
    )

    f.write(
        "| Dataset | Description |\n"
    )

    f.write(
        "|---|---|\n"
    )

    f.write(
        "| Customers | Customer master data |\n"
    )

    f.write(
        "| Products | Product catalog and inventory |\n"
    )

    f.write(
        "| Transactions | Sales transaction logs |\n\n"
    )

    # ------------------------------------------------
    # Dataset Summary
    # ------------------------------------------------

    f.write(
        "## Dataset Summary\n\n"
    )

    f.write(
        "| Dataset | Rows | Columns |\n"
    )

    f.write(
        "|---|---|---|\n"
    )

    for dataset, stats in dataset_summary.items():

        f.write(
            f"| {dataset} | "
            f"{stats['rows']} | "
            f"{stats['columns']} |\n"
        )

    f.write("\n")

    # ------------------------------------------------
    # Missing Value Analysis
    # ------------------------------------------------

    f.write(
        "## Missing Value Analysis\n\n"
    )

    for dataset, values in missing_analysis.items():

        f.write(f"### {dataset}\n\n")

        f.write(
            "| Column | Missing Count |\n"
        )

        f.write(
            "|---|---|\n"
        )

        for column, count in values.items():

            f.write(
                f"| {column} | {count} |\n"
            )

        f.write("\n")

    # ------------------------------------------------
    # Duplicate Analysis
    # ------------------------------------------------

    f.write(
        "## Duplicate Record Analysis\n\n"
    )

    f.write(
        "| Dataset | Duplicate Rows |\n"
    )

    f.write(
        "|---|---|\n"
    )

    for dataset, count in duplicate_analysis.items():

        f.write(
            f"| {dataset} | {count} |\n"
        )

    f.write("\n")

    # ------------------------------------------------
    # Referential Integrity
    # ------------------------------------------------

    f.write(
        "## Referential Integrity Audit\n\n"
    )

    f.write(
        "| Validation | Invalid Records |\n"
    )

    f.write(
        "|---|---|\n"
    )

    f.write(
        f"| Invalid Customer References | "
        f"{invalid_customers} |\n"
    )

    f.write(
        f"| Invalid Product References | "
        f"{invalid_products} |\n\n"
    )

    # ------------------------------------------------
    # Negative Value Analysis
    # ------------------------------------------------

    f.write(
        "## Business Rule Validation\n\n"
    )

    f.write(
        "| Validation | Invalid Records |\n"
    )

    f.write(
        "|---|---|\n"
    )

    f.write(
        f"| Negative Stock Values | "
        f"{negative_stock} |\n"
    )

    f.write(
        f"| Negative Price Values | "
        f"{negative_price} |\n"
    )

    f.write(
        f"| Invalid Quantities | "
        f"{invalid_quantity} |\n\n"
    )

    # ------------------------------------------------
    # Data Cleaning Actions
    # ------------------------------------------------

    f.write(
        "## Data Cleaning Actions Performed\n\n"
    )

    f.write(
        "- Standardized column names\n"
    )

    f.write(
        "- Assigned default values "
        "for missing data\n"
    )

    f.write(
        "- Removed duplicate records\n"
    )

    f.write(
        "- Validated schema integrity\n"
    )

    f.write(
        "- Validated referential integrity\n"
    )

    f.write(
        "- Flagged invalid business values\n\n"
    )

    # ------------------------------------------------
    # Business Impact
    # ------------------------------------------------

    f.write(
        "## Business Impact\n\n"
    )

    f.write(
        "The audit process identified "
        "data quality issues that could "
        "impact revenue reporting, "
        "inventory planning, "
        "and customer analytics. "
        "All critical integrity checks "
        "were implemented to ensure "
        "accurate downstream analytics.\n\n"
    )

    # ------------------------------------------------
    # Recommendations
    # ------------------------------------------------

    f.write(
        "## Recommendations\n\n"
    )

    f.write(
        "- Implement automated "
        "data validation pipelines\n"
    )

    f.write(
        "- Enforce database constraints "
        "at ingestion time\n"
    )

    f.write(
        "- Introduce data quality monitoring\n"
    )

    f.write(
        "- Add anomaly detection "
        "for inventory fluctuations\n"
    )

    f.write(
        "- Implement scheduled ETL orchestration\n"
    )

print(
    f"\nFormal Audit Report Generated:\n"
)

print(report_file)