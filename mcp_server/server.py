from mcp.server.mcpserver import MCPServer

from mcp_server.database import (
    list_warehouse_tables,
    describe_warehouse_table,
)

mcp = MCPServer("Ecommerce Warehouse MCP")

@mcp.tool()
def list_tables() -> list[dict[str, str]]:
    """List available warehouse tables and views."""
    return list_warehouse_tables()

@mcp.tool()
def describe_table(
    table_name: str,
) -> list[dict[str, str]]:
    """Describe columns in an analytics warehouse table."""
    return describe_warehouse_table(table_name)

if __name__ == "__main__":
    mcp.run(transport="stdio")