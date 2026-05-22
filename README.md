# Ecommerce Warehouse with dbt

## Overview

This project is a local analytics engineering and data warehouse project built with Python, PostgreSQL, Docker, and dbt.
It demonstrates how to move from raw CSV data to an analytics-ready warehouse using a modern ELT workflow:
1. Raw CSV customer and order data is loaded into a PostgreSQL 'raw' schema.
2. dbt staging models clean and type-cast the raw source data.
3. dbt mart models build analytics-ready fact and dimension tables.
4. dbt tests validate key assumptions such as uniqueness and non-null constraints.
5. dbt docs generate model documentation and lineage graphs.

## Tech Stack

- Language: Python 3
- Database / Warehouse: PostgreSQL
- Data Loading: pandas, SQLAlchemy
- Transformation / Modeling: dbt-postgres
- Containerization: Docker, Docker Compose
- Tools: Git/GitHub, Bash/Git Bash, virtualenv

## Project Structure

ecommerce_warehouse_dbt/
 data/
   raw/
     customers.csv                 # Raw customer data
     orders.csv                    # Raw order data
 models/
   staging/
     stg_customers.sql             # Staging model for customers
     stg_orders.sql                # Staging model for orders
     staging.yml                   # Staging model docs and tests
   marts/
     dim_customers.sql             # Customer dimension model
     fct_orders.sql                # Order fact model
     fct_daily_sales.sql           # Aggregated daily sales fact model
     marts.yml                     # Mart model docs and tests
 scripts/
   load_raw_to_postgres.py         # Loads raw CSVs into PostgreSQL raw schema
 analyses/                         # dbt analyses folder
 macros/                           # dbt macros folder
 seeds/                            # dbt seeds folder
 snapshots/                        # dbt snapshots folder
 tests/                            # dbt custom tests folder
 warehouse_docs/                   # Optional screenshots / notes
 docker-compose.yml                # PostgreSQL container setup
 dbt_project.yml                   # dbt project config
 requirements.txt                  # Python dependencies
 .gitignore
 README.md

## Running Locally

1. Start PostgreSQL:
```bash
docker compose up -d db
```
2. Activate virtual environment:
```bash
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

