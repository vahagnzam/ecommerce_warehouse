from mcp.server.mcpserver import MCPServer

from mcp_server.database import (
    list_warehouse_tables,
    describe_warehouse_table,
    get_sales_summary_data,
    get_daily_sales_data,
    get_top_customers_data,
    get_customer_metrics_data,
)

mcp = MCPServer("Ecommerce Warehouse MCP")

@mcp.tool()
def list_tables() -> list[dict[str, str]]:
    """List available warehouse tables and views."""
    return list_warehouse_tables()

@mcp.tool()
def describe_table(table_name: str) -> list[dict[str, str]]:
    """Describe columns in an analytics warehouse table."""
    return describe_warehouse_table(table_name)

@mcp.tool()
def get_sales_summary() -> dict:
    """Return total orders, units sold, revenue, and average order value."""
    return get_sales_summary_data()

@mcp.tool()
def get_daily_sales(
    product_category: str | None = None,
) -> list[dict]:
    """Get daily sales, optionally filtered by product category."""
    return get_daily_sales_data(product_category)

@mcp.tool()
def get_top_customers(limit: int = 5) -> list[dict]:
    """Rank purchasing customers by total spending."""
    return get_top_customers_data(limit)

@mcp.tool()
def get_customer_metrics() -> dict:
    """Return customer counts, purchase activity, and revenue metrics."""
    return get_customer_metrics_data()

if __name__ == "__main__":
    mcp.run(transport="stdio")