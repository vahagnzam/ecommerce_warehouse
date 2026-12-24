import os

from sqlalchemy import create_engine, text

def get_engine():
    database_url = os.environ.get("WAREHOUSE_DATABASE_URL")

    if not database_url:
        raise RuntimeError(
            "WAREHOUSE_DATABASE_URL environment variable is not set."
        )

    return create_engine(database_url)

def list_warehouse_tables():
    engine = get_engine()

    query = text("""
        SELECT table_schema, table_name
        FROM information_schema.tables
        WHERE table_schema IN ('raw', 'analytics')
          AND table_type IN ('BASE TABLE', 'VIEW')
        ORDER BY table_schema, table_name
    """)

    with engine.connect() as connection:
        rows = connection.execute(query).mappings().all()

    engine.dispose()

    return [dict(row) for row in rows]