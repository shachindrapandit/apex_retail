from graphviz import Digraph
from pathlib import Path

# ------------------------------------------------
# Output Directory
# ------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

OUTPUT_DIR = BASE_DIR / "docs" / "erd"

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

# ------------------------------------------------
# Create ERD Graph
# ------------------------------------------------

erd = Digraph(
    "Retail_ERD",
    filename=str(OUTPUT_DIR / "retail_erd"),
    format="png"
)

erd.attr(rankdir="LR")

erd.attr(
    "node",
    shape="record",
    style="filled",
    fillcolor="lightblue"
)

# ------------------------------------------------
# Customers Table
# ------------------------------------------------

customers_table = """

{
CUSTOMERS |

PK customer_id\l
customer_name\l
email\l
city\l
}
"""

erd.node(
    "CUSTOMERS",
    customers_table
)

# ------------------------------------------------
# Products Table
# ------------------------------------------------

products_table = """

{
PRODUCTS |

PK product_id\l
product_name\l
category\l
price\l
stock\l
}
"""

erd.node(
    "PRODUCTS",
    products_table
)

# ------------------------------------------------
# Transactions Table
# ------------------------------------------------

transactions_table = """

{
TRANSACTIONS |

PK transaction_id\l
date\l
FK customer_id\l
FK product_id\l
quantity\l
}
"""

erd.node(
    "TRANSACTIONS",
    transactions_table
)

# ------------------------------------------------
# Relationships
# ------------------------------------------------

erd.edge(
    "CUSTOMERS",
    "TRANSACTIONS",
    label="1-to-many"
)

erd.edge(
    "PRODUCTS",
    "TRANSACTIONS",
    label="1-to-many"
)

# ------------------------------------------------
# Render ERD
# ------------------------------------------------

output_path = erd.render(
    cleanup=True
)

print(
    f"\nERD Generated Successfully:\n"
)

print(output_path)