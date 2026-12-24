import asyncio

from mcp import Client
from mcp_server.server import mcp

async def main():
    async with Client(mcp) as client:
        tools = await client.list_tools()

        print("Available tools:")
        for tool in tools.tools:
            print("-", tool.name)

        result = await client.call_tool("list_tables", {})
        print("\nResult:")
        print(result)

if __name__ == "__main__":
    asyncio.run(main())