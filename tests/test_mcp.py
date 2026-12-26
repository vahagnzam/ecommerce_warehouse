import asyncio
from mcp import Client
from mcp_server.server import mcp

async def main():
    async with Client(mcp) as client:
        tools = await client.list_tools()

        print("\nAVAILABLE MCP TOOLS")
        for tool in tools.tools:
            print("-", tool.name)

        expected_tools = {
            "list_tables",
            "describe_table",
            "get_sales_summary",
            "get_daily_sales",
            "get_top_customers",
            "get_customer_metrics",
        }

        discovered_tools = {
            tool.name for tool in tools.tools
        }

        assert expected_tools.issubset(discovered_tools), (
            "One or more expected MCP tools are missing."
        )

        test_cases = [
            ("list_tables", {}),
            ("describe_table", {"table_name": "fct_orders"}),
            ("get_sales_summary", {}),
            ("get_daily_sales", {}),
            ("get_top_customers", {"limit": 3}),
            ("get_customer_metrics", {}),
        ]

        for tool_name, arguments in test_cases:
            print(f"\nTESTING: {tool_name}")

            result = await client.call_tool(
                tool_name,
                arguments,
            )

            if result.is_error:
                raise RuntimeError(
                    f"{tool_name} returned an MCP error: {result}"
                )

            print(result)

        print("\nAll six MCP tool smoke tests passed.")

if __name__ == "__main__":
    asyncio.run(main())