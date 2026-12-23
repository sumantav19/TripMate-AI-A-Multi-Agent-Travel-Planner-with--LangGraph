import asyncio
from mcp_client_test import get_all_tools, tavily_mcp_search

if __name__ == "__main__":
    # asyncio.run(get_all_tools())
    asyncio.run(tavily_mcp_search("What is the latest news of AI?"))