
import asyncio
import sys
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport


PROJECT_ROOT = Path(__file__).resolve().parent.parent

transport = StdioTransport(
    command=sys.executable,
    args=["server/learning_server.py"],
    cwd=str(PROJECT_ROOT),
)

client = Client(transport)


async def main():
    async with client:
        print("\n=== 1. Available MCP Tools ===")

        tools = await client.list_tools()

        for tool in tools:
            print(f"- {tool.name}")

        print("\n=== 2. Search Topics ===")

        search_result = await client.call_tool(
            "search_topics",
            {"query": "decorators"}
        )
        print(search_result)

        print("\n=== 3. Get Topic Details ===")

        details_result = await client.call_tool(
            "get_topic_details",
            {"topic_id": "python-decorators"}
        )
        print(details_result)

        print("\n=== 4. Read Topic Catalog Resource ===")

        catalog_result = await client.read_resource(
            "topics://catalog"
        )
        print(catalog_result)

        print("\n=== 5. Test Invalid Topic ID ===")

        invalid_result = await client.call_tool(
            "get_topic_details",
            {"topic_id": "unknown-topic"}
        )
        print(invalid_result)

        print("\n=== 6. Available MCP Prompts ===")

        prompts = await client.list_prompts()

        for prompt in prompts:
            print(f"- {prompt.name}")

        print("\n=== 7. Test Study Recommendation Prompt ===")

        prompt_result = await client.get_prompt(
            "study_recommendation",
            {"topic_or_goal": "Python decorators"}
        )

        print(prompt_result)


if __name__ == "__main__":
    asyncio.run(main())

