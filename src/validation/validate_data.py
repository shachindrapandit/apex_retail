import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[2]))

import sys

# ------------------------------------------------
# Add Project Root To Python Path
# ------------------------------------------------

sys.path.append(str(Path(__file__).resolve().parents[2]))

# ------------------------------------------------
# Imports
# ------------------------------------------------

import pandas as pd

from src.utils.logger import logger

from src.validation.schemas import (
    customers_schema,
    products_schema,
    transactions_schema
)

# ------------------------------------------------
# Base Directories
# ------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

CLEANED_DATA_DIR = BASE_DIR / "data" / "cleaned"

AUDIT_REPORT_DIR = BASE_DIR / "reports" / "audit"

AUDIT_REPORT_DIR.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------
# Load Cleaned Data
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
# Print Column Names (Debugging)
# ------------------------------------------------

print("\nCustomers Columns:")
print(customers_df.columns.tolist())

print("\nProducts Columns:")
print(products_df.columns.tolist())

print("\nTransactions Columns:")
print(transactions_df.columns.tolist())

# ------------------------------------------------
# Audit Findings Collector
# ------------------------------------------------

audit_findings = []

# ------------------------------------------------
# Duplicate Audit
# ------------------------------------------------


def audit_duplicates(df, dataset_name):

    duplicates = df[df.duplicated()]

    count = len(duplicates)

    if count > 0:

        message = (
            f"{dataset_name}: Found {count} duplicate rows"
        )

        logger.warning(message)

        audit_findings.append(message)

        duplicate_file = (
            AUDIT_REPORT_DIR /
            f"{dataset_name}_duplicates.csv"
        )

        duplicates.to_csv(
            duplicate_file,
            index=False
        )

        print(message)

    else:

        print(f"{dataset_name}: No duplicates found")


# ------------------------------------------------
# Orphan Record Detection
# ------------------------------------------------


def audit_orphan_transactions():

    # --------------------------------------------
    # Invalid Customer References
    # --------------------------------------------

    invalid_customers = transactions_df[
        ~transactions_df["customer_id"].isin(
            customers_df["customer_id"]
        )
    ]

    # --------------------------------------------
    # Invalid Product References
    # --------------------------------------------

    invalid_products = transactions_df[
        ~transactions_df["product_id"].isin(
            products_df["product_id"]
        )
    ]

    # --------------------------------------------
    # Customer Validation
    # --------------------------------------------

    if len(invalid_customers) > 0:

        message = (
            f"Found {len(invalid_customers)} "
            f"transactions with invalid customers"
        )

        logger.warning(message)

        audit_findings.append(message)

        invalid_customers.to_csv(
            AUDIT_REPORT_DIR /
            "invalid_customer_transactions.csv",
            index=False
        )

        print(message)

    else:

        print("No invalid customer references found")

    # --------------------------------------------
    # Product Validation
    # --------------------------------------------

    if len(invalid_products) > 0:

        message = (
            f"Found {len(invalid_products)} "
            f"transactions with invalid products"
        )

        logger.warning(message)

        audit_findings.append(message)

        invalid_products.to_csv(
            AUDIT_REPORT_DIR /
            "invalid_product_transactions.csv",
            index=False
        )

        print(message)

    else:

        print("No invalid product references found")


# ------------------------------------------------
# Negative Value Audit
# ------------------------------------------------


def audit_negative_values():

    # --------------------------------------------
    # Negative Prices
    # --------------------------------------------

    negative_price = products_df[
        products_df["price"] < 0
    ]

    # --------------------------------------------
    # Negative Stock
    # --------------------------------------------

    negative_stock = products_df[
        products_df["stock"] < 0
    ]

    # --------------------------------------------
    # Invalid Quantity
    # --------------------------------------------

    negative_quantity = transactions_df[
        transactions_df["quantity"] <= 0
    ]

    # --------------------------------------------
    # Price Validation
    # --------------------------------------------

    if len(negative_price) > 0:

        message = (
            f"Found {len(negative_price)} "
            f"negative prices"
        )

        logger.warning(message)

        audit_findings.append(message)

        negative_price.to_csv(
            AUDIT_REPORT_DIR /
            "negative_prices.csv",
            index=False
        )

        print(message)

    else:

        print("No negative prices found")

    # --------------------------------------------
    # Stock Validation
    # --------------------------------------------

    if len(negative_stock) > 0:

        message = (
            f"Found {len(negative_stock)} "
            f"negative stock records"
        )

        logger.warning(message)

        audit_findings.append(message)

        negative_stock.to_csv(
            AUDIT_REPORT_DIR /
            "negative_stock.csv",
            index=False
        )

        print(message)

    else:

        print("No negative stock records found")

    # --------------------------------------------
    # Quantity Validation
    # --------------------------------------------

    if len(negative_quantity) > 0:

        message = (
            f"Found {len(negative_quantity)} "
            f"invalid quantities"
        )

        logger.warning(message)

        audit_findings.append(message)

        negative_quantity.to_csv(
            AUDIT_REPORT_DIR /
            "invalid_quantities.csv",
            index=False
        )

        print(message)

    else:

        print("No invalid quantities found")


# ------------------------------------------------
# Schema Validation
# ------------------------------------------------


def validate_schema():

    try:

        customers_schema.validate(
            customers_df
        )

        products_schema.validate(
            products_df
        )

        transactions_schema.validate(
            transactions_df
        )

        print("\nSchema validation passed")

        logger.info(
            "Schema validation passed"
        )

    except Exception as e:

        logger.error(str(e))

        audit_findings.append(str(e))

        print("\nSchema validation failed")

        print(str(e))


# ------------------------------------------------
# Save Audit Summary
# ------------------------------------------------


def save_audit_summary():

    report_file = (
        AUDIT_REPORT_DIR /
        "data_audit_summary.txt"
    )

    with open(report_file, "w") as f:

        f.write("DATA AUDIT SUMMARY\n")

        f.write("=" * 50 + "\n\n")

        if len(audit_findings) == 0:

            f.write("No issues found\n")

        else:

            for finding in audit_findings:

                f.write(f"- {finding}\n")

    print(
        f"\nSaved audit summary: {report_file}"
    )


# ------------------------------------------------
# Main Execution
# ------------------------------------------------

if __name__ == "__main__":

    print("\nStarting Data Validation & Audit\n")

    # --------------------------------------------
    # Duplicate Checks
    # --------------------------------------------

    audit_duplicates(
        customers_df,
        "customers"
    )

    audit_duplicates(
        products_df,
        "products"
    )

    audit_duplicates(
        transactions_df,
        "transactions"
    )

    # --------------------------------------------
    # Referential Integrity
    # --------------------------------------------

    audit_orphan_transactions()

    # --------------------------------------------
    # Negative Value Checks
    # --------------------------------------------

    audit_negative_values()

    # --------------------------------------------
    # Schema Validation
    # --------------------------------------------

    validate_schema()

    # --------------------------------------------
    # Save Audit Report
    # --------------------------------------------

    save_audit_summary()

    print(
        "\nValidation completed successfully"
    )