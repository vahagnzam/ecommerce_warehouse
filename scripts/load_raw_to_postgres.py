import os
import pandas as pd
from sqlalchemy import create_engine, text

DB_URL = "postgresql+psycopg2://postgres:postgres@localhost:5435/warehouse"

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

CUSTOMERS_CSV = os.path.join(RAW_DIR, "customers.csv")
ORDERS_CSV = os.path.join(RAW_DIR, "orders.csv")


def main():
    engine = create_engine(DB_URL)

    customers_df = pd.read_csv(CUSTOMERS_CSV)
    orders_df = pd.read_csv(ORDERS_CSV)

    with engine.begin() as conn:
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS raw;"))

    customers_df.to_sql(
        "raw_customers",
        engine,
        schema="raw",
        if_exists="replace",
        index=False,
    )

    orders_df.to_sql(
        "raw_orders",
        engine,
        schema="raw",
        if_exists="replace",
        index=False,
    )

    print("Loaded customers.csv into raw.raw_customers")
    print("Loaded orders.csv into raw.raw_orders")


if __name__ == "__main__":
    main()
