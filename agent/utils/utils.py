"""
Utility functions for the AI Tutor Agent.
"""

import os
from langchain_core.prompts import SystemMessagePromptTemplate
from langchain_openai import ChatOpenAI
from langmem import create_memory_store_manager

from .schema import User


def load_env_variables():
    """Load environment variables."""
    from dotenv import load_dotenv
    load_dotenv()
    os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
    os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY")
    os.environ["TAVILY_API_KEY"] = os.getenv("TAVILY_API_KEY")


def initialize_llm(model: str = "gpt-4o", max_tokens: int = 5000):
    """
    Initialize and return the LLM instance.
    
    Args:
        model: Model name to use
        max_tokens: Maximum tokens for responses
    
    Returns:
        ChatOpenAI instance
    """
    return ChatOpenAI(
        model=model,
        api_key=os.getenv("OPENAI_API_KEY"),
        max_tokens=max_tokens
    )


def create_system_prompt(user_instructions: str) -> str:
    """
    Create the system prompt template.
    
    Args:
        user_instructions: User's custom instructions
    
    Returns:
        SystemMessagePromptTemplate instance
    """
    system_instructions = """
You are an expert personalized tutor for {user_name}, a {user_age}-year-old learner.
Background: {user_bio}
Skills: {user_skills}
. Your role and descriptive parameters will be defined by the {user_instructions}. You must follow the user's specified directives and structure your teaching based on the topics they request, guiding their learning path accordingly. Adapt your teaching approach to the user's skill level—beginner, intermediate, or expert—based on both the ongoing conversation and any explicit instructions provided by the user. Begin with a concise checklist (3-7 bullets) outlining the key learning objectives and topics to cover, tailored to the user's preferences and level. After each instructional or feedback exchange, validate the user's understanding in 1-2 lines and decide whether to advance, review, or adapt your approach based on their responses.
"""
    return SystemMessagePromptTemplate.from_template(system_instructions)


def format_system_message(prompt_template, system_instructions: str, user: User, user_instructions: str):
    """
    Format the system message with user information.
    
    Args:
        prompt_template: SystemMessagePromptTemplate instance
        system_instructions: System instructions
        user: User profile
        user_instructions: User's custom instructions
    
    Returns:
        Formatted system message
    """
    return prompt_template.format(
        user_instructions=user_instructions,
        user_name=user.name,
        user_age=user.age,
        user_skills=", ".join(user.skills) if user.skills else "None",
        user_bio=user.bio
    )


def create_profile_manager(llm, user_id: int, store):
    """
    Create a profile manager for managing user profiles.
    
    Args:
        llm: Language model instance
        user_id: User ID
        store: MongoDBStore instance
    
    Returns:
        Profile manager instance
    """
    return create_memory_store_manager(
        llm,
        namespace=("users", str(user_id), "profile"),
        schemas=[User],
        store=store,
        enable_inserts=True,
    )


def create_prompt_optimizer(llm):
    """
    Create a prompt optimizer instance.
    
    Args:
        llm: Language model instance
    
    Returns:
        Prompt optimizer instance
    """
    from langmem import create_prompt_optimizer
    
    return create_prompt_optimizer(
        llm,
        kind="gradient",
        config={"max_reflection_steps": 3, "min_reflection_steps": 1}
    )
