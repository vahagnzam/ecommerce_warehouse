import os
from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import create_engine, text

ALLOWED_TABLES = {
    "stg_customers",
    "stg_orders",
    "dim_customers",
    "fct_orders",
    "fct_daily_sales",
}

def get_engine():
    database_url = os.environ.get("WAREHOUSE_DATABASE_URL")

    if not database_url:
        raise RuntimeError(
            "WAREHOUSE_DATABASE_URL environment variable is not set."
        )

    return create_engine(database_url)

def list_warehouse_tables():
    query = text("""
        SELECT table_schema, table_name
        FROM information_schema.tables
        WHERE table_schema = 'analytics'
          AND table_type IN ('BASE TABLE', 'VIEW')
        ORDER BY table_schema, table_name
    """)

    engine = get_engine()

    try:
        with engine.connect() as connection:
            rows = connection.execute(query).mappings().all()

        return [dict(row) for row in rows]

    finally:
        engine.dispose()

def describe_warehouse_table(table_name: str):
    if table_name not in ALLOWED_TABLES:
        raise ValueError(
            f"Table '{table_name}' is not available."
        )

    query = text("""
        SELECT
            column_name,
            data_type,
            is_nullable
        FROM information_schema.columns
        WHERE table_schema = 'analytics'
          AND table_name = :table_name
        ORDER BY ordinal_position
    """)

    engine = get_engine()

    try:
        with engine.connect() as connection:
            rows = connection.execute(
                query,
                {"table_name": table_name},
            ).mappings().all()

        return [dict(row) for row in rows]

    finally:
        engine.dispose()

def _serialize_row(row):
    result = {}

    for key, value in dict(row).items():
        if isinstance(value, Decimal):
            result[key] = str(value)
        elif isinstance(value, (date, datetime)):
            result[key] = value.isoformat()
        else:
            result[key] = value

    return result

def _fetch_all(query, params=None):
    engine = get_engine()

    try:
        with engine.connect() as connection:
            rows = connection.execute(
                text(query),
                params or {},
            ).mappings().all()

        return [_serialize_row(row) for row in rows]

    finally:
        engine.dispose()

def get_sales_summary_data():
    query = """
        SELECT
            COUNT(*) AS total_orders,
            COALESCE(SUM(quantity), 0) AS total_items_sold,
            COALESCE(SUM(order_revenue), 0) AS total_revenue,
            COALESCE(AVG(order_revenue), 0) AS average_order_value
        FROM analytics.fct_orders
    """
    return _fetch_all(query)[0]

def get_daily_sales_data(product_category: str | None = None):
    query = """
        SELECT
            order_date,
            product_category,
            total_orders,
            total_quantity,
            total_revenue
        FROM analytics.fct_daily_sales
        WHERE (
            :product_category IS NULL
            OR product_category = :product_category
        )
        ORDER BY order_date, product_category
        LIMIT 100
    """
    return _fetch_all(
        query,
        {"product_category": product_category},
    )

def get_top_customers_data(limit: int = 5):
    if not 1 <= limit <= 50:
        raise ValueError("Limit must be between 1 and 50.")

    query = """
        SELECT
            c.customer_id,
            c.customer_name,
            c.country,
            COUNT(o.order_id) AS total_orders,
            COALESCE(SUM(o.order_revenue), 0) AS total_spent
        FROM analytics.dim_customers AS c
        JOIN analytics.fct_orders AS o
            ON c.customer_id = o.customer_id
        GROUP BY
            c.customer_id,
            c.customer_name,
            c.country
        ORDER BY total_spent DESC, c.customer_id
        LIMIT :limit
    """
    return _fetch_all(query, {"limit": limit})

def get_customer_metrics_data():
    query = """
        SELECT
            (SELECT COUNT(*)
             FROM analytics.dim_customers) AS total_customers,

            COUNT(DISTINCT customer_id) AS purchasing_customers,

            COUNT(*) AS total_orders,

            COALESCE(SUM(order_revenue), 0) AS total_revenue,

            COALESCE(
                SUM(order_revenue)
                / NULLIF(COUNT(DISTINCT customer_id), 0),
                0
            ) AS revenue_per_purchasing_customer

        FROM analytics.fct_orders
    """
    return _fetch_all(query)[0]