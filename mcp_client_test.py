import os
import asyncio
import certifi
from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient

os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUEST_CA_BUNDLE"] =certifi.where()

load_dotenv()

TAVILY_API_KEY = os.getenv("TRAVILY_API_KEY")

# mention list of servers
client = MultiServerMCPClient(
    {
        "tavily" :{
            "transport": "http",
            "url" :  "https://mcp.tavily.com/mcp/",
            "headers" : {"Authorization": f"Bearer {TAVILY_API_KEY}"}
        }
    }
)


async def get_all_tools():
    tools = await client.get_tools()
    print("\n Available tools:\n")

    for tool in tools:
        print(tool.name)

#This contains Tavily search tool 
tavily_search_tool = None

async def get_tavily_search_tool():
    global tavily_search_tool
    if tavily_search_tool is not None:
        return

    tools = await client.get_tools()
    print("\n Available tools:\n")
    
    for tool in tools:
            print(tool.name)

    tavily_search_tool = next(
         tool
         for tool in tools
         if tool.name == "tavily_search"
    )

async def tavily_mcp_search(query: str):
    await get_tavily_search_tool()
    result = await tavily_search_tool.ainvoke({
          "query": query
    })
    #  print(result)
    return result
    


