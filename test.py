import asyncio
from mcp_client import get_all_tools, tavily_mcp_search


# async def main():
#     tools = await get_all_tools()
#     print(tools)

async def main():
    tools = await tavily_mcp_search("Latest News about AI!")
    print(tools)

if __name__ == "__main__":
    asyncio.run(main())