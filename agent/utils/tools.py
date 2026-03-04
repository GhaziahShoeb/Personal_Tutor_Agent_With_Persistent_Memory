"""
Tool definitions for the AI Tutor Agent.
"""

from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode
from langchain_tavily import TavilySearch
from langmem import create_manage_memory_tool, create_search_memory_tool
from langchain_openai import OpenAIEmbeddings
from langgraph.store.mongodb import MongoDBStore
import pymongo


@tool("web_search", description="Search tool for getting the latest insights about any topic whenever user asks for latest news")
def web_search(query: str) -> str:
    """Perform a web search using TavilySearch and return results."""
    search_tool = TavilySearch(
        max_results=1,
        topic="general",
        include_images=True,
        include_image_descriptions=True,
        include_domains=None
    )
    
    return search_tool.invoke(query)


def create_memory_tools(db_uri: str, db_name: str = "AITutor", collection_name: str = "Long_Term_memory"):
    """
    Create memory management tools for the agent.
    
    Args:
        db_uri: MongoDB connection URI
        db_name: Database name
        collection_name: Collection name
    
    Returns:
        Tuple of (manage_tool, search_tool, store)
    """
    # Create a pymongo client and get the specific collection
    client = pymongo.MongoClient(db_uri)
    collection = client[db_name][collection_name]

    # Pass the pymongo Collection object to MongoDBStore
    store = MongoDBStore(collection=collection)
    store.embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    store.sep = "/"

    # Manage short-term memory
    manage_short_term_tool = create_manage_memory_tool(
        namespace=("memories",),
        store=store,
        actions_permitted=("create", "update", "delete"),
        instructions="Maintain the short-term conversational memory for this thread only."
    )

    # Search short-term memory
    search_short_term_tool = create_search_memory_tool(
        namespace=("memories",),
        store=store,
    )

    return manage_short_term_tool, search_short_term_tool, store


def create_tools_list(manage_memory_tool, search_memory_tool):
    """Create a list of all tools for the agent."""
    return [web_search, manage_memory_tool, search_memory_tool]


def create_tools_node(tools: list):
    """Create a ToolNode from a list of tools."""
    return ToolNode(tools)
