import pandera.pandas as pa

from pandera import Column
from pandera import DataFrameSchema

# ------------------------------------------
# Customers Schema
# ------------------------------------------

customers_schema = DataFrameSchema({

    "customer_id": Column(int, nullable=False),

    "customer_name": Column(str, nullable=False),

    "email": Column(str, nullable=False),

    "city": Column(str, nullable=False),
})

# ------------------------------------------
# Products Schema
# ------------------------------------------

products_schema = DataFrameSchema({

    "product_id": Column(int, nullable=False),

    "product_name": Column(str, nullable=False),

    "category": Column(str, nullable=False),

    "price": Column(
        float,
        nullable=False,
        checks=pa.Check.ge(0)
    ),

    "stock": Column(
        int,
        nullable=False,
        checks=pa.Check.ge(0)
    ),
})

# ------------------------------------------
# Transactions Schema
# ------------------------------------------

transactions_schema = DataFrameSchema({

    "transaction_id": Column(int, nullable=False),

    "date": Column(str, nullable=False),

    "customer_id": Column(int, nullable=False),

    "product_id": Column(int, nullable=False),

    "quantity": Column(
        int,
        nullable=False,
        checks=pa.Check.gt(0)
    ),
})