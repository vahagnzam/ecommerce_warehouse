from datetime import date
from decimal import Decimal

import pytest

from mcp_server import database

def test_serialize_row():
    row = {
        "order_date": date(2023, 1, 1),
        "revenue": Decimal("125.50"),
        "total_orders": 3,
    }

    result = database._serialize_row(row)

    assert result == {
        "order_date": "2023-01-01",
        "revenue": "125.50",
        "total_orders": 3,
    }

def test_missing_database_url(monkeypatch):
    monkeypatch.delenv(
        "WAREHOUSE_DATABASE_URL",
        raising=False,
    )

    with pytest.raises(RuntimeError):
        database.get_engine()

def test_invalid_table_name():
    with pytest.raises(ValueError):
        database.describe_warehouse_table("users")

def test_sql_injection_table_name():
    with pytest.raises(ValueError):
        database.describe_warehouse_table(
            "fct_orders; DROP TABLE analytics.fct_orders"
        )

def test_sales_summary(monkeypatch):
    expected = {
        "total_orders": 10,
        "total_items_sold": 15,
        "total_revenue": "1000.00",
        "average_order_value": "100.00",
    }

    monkeypatch.setattr(
        database,
        "_fetch_all",
        lambda query, params=None: [expected],
    )

    assert database.get_sales_summary_data() == expected

def test_daily_sales_filter(monkeypatch):
    captured = {}

    def fake_fetch(query, params=None):
        captured["params"] = params
        return []

    monkeypatch.setattr(
        database,
        "_fetch_all",
        fake_fetch,
    )

    result = database.get_daily_sales_data("Electronics")

    assert result == []
    assert captured["params"] == {
        "product_category": "Electronics"
    }

def test_top_customers_limit(monkeypatch):
    captured = {}

    def fake_fetch(query, params=None):
        captured["params"] = params
        return []

    monkeypatch.setattr(
        database,
        "_fetch_all",
        fake_fetch,
    )

    database.get_top_customers_data(3)

    assert captured["params"] == {"limit": 3}

@pytest.mark.parametrize("limit", [0, -1, 51, 100])
def test_invalid_top_customers_limit(limit):
    with pytest.raises(ValueError):
        database.get_top_customers_data(limit)

def test_customer_metrics(monkeypatch):
    expected = {
        "total_customers": 5,
        "purchasing_customers": 5,
        "total_orders": 10,
        "total_revenue": "1000.00",
        "revenue_per_purchasing_customer": "200.00",
    }

    monkeypatch.setattr(
        database,
        "_fetch_all",
        lambda query, params=None: [expected],
    )

    result = database.get_customer_metrics_data()

    assert result == expected