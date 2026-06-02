import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[2]))

import pandas as pd
import missingno as msno
import matplotlib.pyplot as plt

from src.ingestion.load_data import load_all_data

# ---------------------------------------------------
# Base Directories
# ---------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

PROFILE_REPORT_DIR = BASE_DIR / "reports" / "profiling"

CLEANED_DATA_DIR = BASE_DIR / "data" / "cleaned"

PROFILE_REPORT_DIR.mkdir(parents=True, exist_ok=True)
CLEANED_DATA_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------
# Default Missing Value Strategy
# ---------------------------------------------------

DEFAULT_VALUES = {
    "object": "UNKNOWN",
    "string": "UNKNOWN",
    "float64": 0.00,
    "int64": 0,
}

# ---------------------------------------------------
# Fill Missing Values Based On Datatype
# ---------------------------------------------------


def fill_missing_values(df, dataset_name):

    print(f"\nHandling missing values for: {dataset_name}")

    missing_before = df.isnull().sum()

    print("\nMissing values BEFORE cleaning:")
    print(missing_before)

    for column in df.columns:

        dtype = str(df[column].dtype)

        missing_count = df[column].isnull().sum()

        if missing_count > 0:

            # Get default value based on datatype
            default_value = DEFAULT_VALUES.get(dtype, "UNKNOWN")

            print(
                f"Filling {missing_count} missing values in '{column}' "
                f"with default value: {default_value}"
            )

            df[column] = df[column].fillna(default_value)

    missing_after = df.isnull().sum()

    print("\nMissing values AFTER cleaning:")
    print(missing_after)

    return df


# ---------------------------------------------------
# Profiling Function
# ---------------------------------------------------


def profile_dataframe(df, name):

    print(f"\n{'='*60}")
    print(f"PROFILE REPORT: {name}")
    print(f"{'='*60}")

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nStatistical Summary:")
    print(df.describe(include='all'))

    # -----------------------------------------------
    # Save Profile Report
    # -----------------------------------------------

    report_file = PROFILE_REPORT_DIR / f"{name}_profile.txt"

    with open(report_file, "w") as f:

        f.write(f"PROFILE REPORT: {name}\n")

        f.write(f"\nShape:\n{str(df.shape)}\n")

        f.write(f"\nColumns:\n{str(df.columns.tolist())}\n")

        f.write(f"\nData Types:\n{str(df.dtypes)}\n")

        f.write(f"\nMissing Values:\n{str(df.isnull().sum())}\n")

        f.write(f"\nDuplicate Rows:\n{str(df.duplicated().sum())}\n")

        f.write(f"\nSummary:\n{str(df.describe(include='all'))}\n")

    print(f"\nSaved report: {report_file}")

    # -----------------------------------------------
    # Missing Value Visualization
    # -----------------------------------------------

    plt.figure(figsize=(10, 5))

    msno.matrix(df)

    chart_file = PROFILE_REPORT_DIR / f"{name}_missing_values.png"

    plt.savefig(chart_file)

    plt.close()

    print(f"Saved missing value chart: {chart_file}")


    # ---------------------------------------------------
    # Handle Negative Values
    # ---------------------------------------------------

def handle_negative_values(df, dataset_name):

    print(f"\nHandling negative values for: {dataset_name}")

    # ---------------------------------------------
    # Products Dataset
    # ---------------------------------------------

    if dataset_name == "products":

        # Negative price
        negative_price_count = (
            df["price"] < 0
        ).sum()

        if negative_price_count > 0:

            print(
                f"Fixing {negative_price_count} "
                f"negative price values"
            )

            df.loc[
                df["price"] < 0,
                "price"
            ] = 0.00

        # Negative stock
        negative_stock_count = (
            df["stock"] < 0
        ).sum()

        if negative_stock_count > 0:

            print(
                f"Fixing {negative_stock_count} "
                f"negative stock values"
            )

            df.loc[
                df["stock"] < 0,
                "stock"
            ] = 0

    # ---------------------------------------------
    # Transactions Dataset
    # ---------------------------------------------

    if dataset_name == "transactions":

        negative_quantity_count = (
            df["quantity"] <= 0
        ).sum()

        if negative_quantity_count > 0:

            print(
                f"Fixing {negative_quantity_count} "
                f"invalid quantity values"
            )

            df.loc[
                df["quantity"] <= 0,
                "quantity"
            ] = 1

    return df



    # -----------------------------------------------
    # Save Cleaned CSV
    # -----------------------------------------------

    cleaned_file = CLEANED_DATA_DIR / f"{name}_cleaned.csv"

    df.to_csv(cleaned_file, index=False)

    print(f"Saved cleaned dataset: {cleaned_file}")


# ---------------------------------------------------
# Main Execution
# ---------------------------------------------------

if __name__ == "__main__":

    customers_df, products_df, transactions_df = load_all_data()

    # ------------------------------------------------
    # Fill Missing Values
    # ------------------------------------------------

    # ------------------------------------------------
    # Handle Negative Values
    # ------------------------------------------------

    customers_df = handle_negative_values(
        customers_df,
        "customers"
    )

    products_df = handle_negative_values(
        products_df,
        "products"
    )

    transactions_df = handle_negative_values(
        transactions_df,
        "transactions"
    )

    customers_df = fill_missing_values(customers_df, "customers")

    products_df = fill_missing_values(products_df, "products")

    transactions_df = fill_missing_values(
        transactions_df,
        "transactions"
    )

    # ------------------------------------------------
    # Profile Cleaned Data
    # ------------------------------------------------

    profile_dataframe(customers_df, "customers")

    profile_dataframe(products_df, "products")

    profile_dataframe(transactions_df, "transactions")