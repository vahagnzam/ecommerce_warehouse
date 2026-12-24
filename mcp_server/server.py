from mcp.server import MCPServer

from mcp_server.database import list_warehouse_tables

mcp = MCPServer("Ecommerce Warehouse MCP")

@mcp.tool()
def list_tables() -> list[dict[str, str]]:
    """List tables and views in the ecommerce data warehouse."""
    return list_warehouse_tables()

if __name__ == "__main__":
    mcp.run(transport="stdio")