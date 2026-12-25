import os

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