# Ecommerce Warehouse with dbt

## Overview

This project is a local analytics engineering and data warehouse project built with Python, PostgreSQL, Docker, dbt, and MCP.

It demonstrates how to move from raw CSV data to an analytics-ready warehouse using a modern ELT workflow:
1. Raw CSV customer and order data is loaded into a PostgreSQL `raw` schema.
2. dbt staging models clean and type-cast the raw source data.
3. dbt mart models build analytics-ready fact and dimension tables.
4. dbt tests validate key assumptions such as uniqueness and non-null constraints.
5. dbt docs generate model documentation and lineage graphs.
6. An MCP server provides read-only access to warehouse analytics.

## Tech Stack

- Language: Python 3
- Database / Warehouse: PostgreSQL
- Data Loading: pandas, SQLAlchemy
- Transformation / Modeling: dbt-postgres
- MCP Integration: Model Context Protocol (MCP), Python MCP SDK
- Testing: pytest, dbt tests
- Containerization: Docker, Docker Compose
- Tools: Git/GitHub, Bash/Git Bash, virtualenv

## Project Structure

```text
ecommerce_warehouse_dbt/
├── data/
│   └── raw/
│       ├── customers.csv
│       └── orders.csv
├── models/
│   ├── staging/
│   │   ├── stg_customers.sql
│   │   ├── stg_orders.sql
│   │   └── staging.yml
│   └── marts/
│       ├── dim_customers.sql
│       ├── fct_orders.sql
│       ├── fct_daily_sales.sql
│       └── marts.yml
├── mcp_server/
│   ├── __init__.py
│   ├── database.py
│   └── server.py
├── scripts/
│   └── load_raw_to_postgres.py
├── analyses/
├── macros/
├── seeds/
├── snapshots/
├── tests/
│   ├── __init__.py
│   ├── test_database.py
│   └── test_mcp.py
├── warehouse_docs/
├── docker-compose.yml
├── dbt_project.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## Running Locally

1. Start PostgreSQL:

```bash
docker compose up -d db
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/Scripts/activate
```

3. Install dependencies if needed:

```bash
pip install -r requirements.txt
```

4. Load raw CSVs into PostgreSQL:

```bash
python scripts/load_raw_to_postgres.py
```

5. Run dbt models:

```bash
dbt run
```

6. Run dbt tests:

```bash
dbt test
```

7. Generate and view dbt docs:

```bash
dbt docs generate
dbt docs serve
```

## Warehouse Layers

- raw schema:
    - raw.raw_customers
    - raw.raw_orders
- analytics schema:
    - stg_customers
    - stg_orders
    - dim_customers
    - fct_orders
    - fct_daily_sales

## Model Context Protocol (MCP) Integration

This project includes a Python MCP server that provides read-only access to PostgreSQL warehouse analytics.

### Available MCP Tools

| Tool | Description |
|---|---|
| `list_tables` | List analytics tables and views |
| `describe_table` | Inspect table columns and data types |
| `get_sales_summary` | Retrieve overall sales metrics |
| `get_daily_sales` | Retrieve daily sales by category |
| `get_top_customers` | Rank customers by spending |
| `get_customer_metrics` | Retrieve customer metrics |

### Architecture

```text
CSV Data
    |
    v
Python Ingestion
    |
    v
PostgreSQL Raw Schema
    |
    v
dbt Transformations
    |
    v
PostgreSQL Analytics Schema
    |
    v
Read-Only MCP Server
    |
    v
Compatible MCP Client
```

### Running the MCP Server

After completing the local setup and configuring the read-only database role:

1. Set the database connection:

```bash
export WAREHOUSE_DATABASE_URL="postgresql+psycopg2://mcp_reader:YOUR_PASSWORD@localhost:5435/warehouse"
```

2. Start the MCP server:

```bash
python -m mcp_server.server
```

The server uses stdio transport for communication with compatible MCP clients.

### Database Permissions

Create the read-only PostgreSQL role:

```bash
docker compose exec db psql -U postgres -d warehouse
```

```sql
CREATE ROLE mcp_reader LOGIN;
```

Set its password using `\password mcp_reader` in PostgreSQL, then grant permissions:

```sql
GRANT CONNECT ON DATABASE warehouse TO mcp_reader;
GRANT USAGE ON SCHEMA analytics TO mcp_reader;
GRANT SELECT ON ALL TABLES IN SCHEMA analytics TO mcp_reader;

ALTER DEFAULT PRIVILEGES
FOR ROLE postgres
IN SCHEMA analytics
GRANT SELECT ON TABLES TO mcp_reader;

ALTER ROLE mcp_reader
IN DATABASE warehouse
SET default_transaction_read_only = on;
```

The default privileges assume dbt uses the `postgres` role to create models.

### Testing

Run unit tests:

```bash
python -m pytest tests/test_database.py -v
```

Run MCP integration smoke tests:

```bash
python -m tests.test_mcp
```

The MCP integration tests require PostgreSQL to be running and `WAREHOUSE_DATABASE_URL` to be configured.

### Security

- Restricted read-only PostgreSQL role.
- Database credentials provided through environment variables.
- Parameterized SQL queries and restricted table access.
- Validated query limits and database connection cleanup.