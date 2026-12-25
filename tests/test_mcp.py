import asyncio

from mcp import Client
from mcp_server.server import mcp

async def main():
    async with Client(mcp) as client:
        tools = await client.list_tools()

        print("Available MCP tools:")
        for tool in tools.tools:
            print("-", tool.name)

        print("\nTesting list_tables:")
        result = await client.call_tool("list_tables", {})
        print(result)

        print("\nTesting describe_table:")
        result = await client.call_tool(
            "describe_table",
            {"table_name": "fct_orders"},
        )
        print(result)

if __name__ == "__main__":
    asyncio.run(main())