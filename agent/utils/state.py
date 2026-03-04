"""
State definition for the LangGraph agent.
"""

from typing_extensions import TypedDict
from typing import Annotated, List
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages
from langgraph.graph import MessagesState

from .schema import User


class TutorState(MessagesState):
    """State schema for the AI Tutor agent."""
    system_instructions: str
    user_instructions: str
    user_profile: User
    prompt_updated: bool = False
    profile_updated: bool = False
    messages: Annotated[List[AnyMessage], add_messages]
