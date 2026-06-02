import pandas as pd
from pathlib import Path

# ---------------------------------------------------
# Project Root
# ---------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DATA_DIR = BASE_DIR / "data" / "raw"

# ---------------------------------------------------
# File Paths
# ---------------------------------------------------

CUSTOMERS_FILE = RAW_DATA_DIR / "customers.csv"

PRODUCTS_FILE = RAW_DATA_DIR / "products.csv"

TRANSACTIONS_FILE = RAW_DATA_DIR / "transactions.csv"

# ---------------------------------------------------
# Column Standardization
# ---------------------------------------------------


def standardize_column_names(df):

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df


# ---------------------------------------------------
# Load CSV
# ---------------------------------------------------


def load_csv(file_path):

    try:

        df = pd.read_csv(file_path)

        # Standardize columns
        df = standardize_column_names(df)

        print(f"\nLoaded: {file_path.name}")

        print(f"Shape: {df.shape}")

        print(f"Columns: {df.columns.tolist()}")

        return df

    except Exception as e:

        print(f"Error loading {file_path.name}: {e}")

        return pd.DataFrame()


# ---------------------------------------------------
# Load All Data
# ---------------------------------------------------


def load_all_data():

    customers_df = load_csv(CUSTOMERS_FILE)

    products_df = load_csv(PRODUCTS_FILE)

    transactions_df = load_csv(TRANSACTIONS_FILE)

    return customers_df, products_df, transactions_df


# ---------------------------------------------------
# Main
# ---------------------------------------------------

if __name__ == "__main__":

    customers, products, transactions = load_all_data()

    print("\nCustomers Sample:")
    print(customers.head())

    print("\nProducts Sample:")
    print(products.head())

    print("\nTransactions Sample:")
    print(transactions.head())