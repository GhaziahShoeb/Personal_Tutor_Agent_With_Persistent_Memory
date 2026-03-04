"""
Node definitions for the LangGraph agent.
"""

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langgraph.graph import END

from .state import TutorState


def agent_node(state: TutorState, llm_with_tools, prompt_template, user) -> dict:
    """
    Optimized agent logic that dynamically builds the system prompt ONLY when necessary.
    """
    is_first_message = len(state['messages']) == 1
    prompt_has_been_updated = state.get('prompt_updated', False)
    prior_messages = state['messages']
    last_is_human = isinstance(prior_messages[-1], HumanMessage) if prior_messages else False

    if is_first_message or prompt_has_been_updated:
        print("\n--- Prepending full system prompt ---")
        
        current_system_instructions = prompt_template.format(
            user_instructions=state['user_instructions'],
            user_name=user.name,
            user_age=user.age,
            user_skills=", ".join(user.skills) if user.skills else "None",
            user_bio=user.bio
        )
        
        messages_to_send = [current_system_instructions] + state["messages"]
        
        response = llm_with_tools.invoke(messages_to_send)
        
        _updates = {
            "messages": [response],
            "prompt_updated": False,
            "system_instructions": current_system_instructions
        }
        if last_is_human:
            _updates["profile_updated"] = False
        return _updates

    else:
        response = llm_with_tools.invoke(state["messages"])
        
        _updates = {"messages": [response]}
        if last_is_human:
            _updates["profile_updated"] = False
        return _updates


def update_profile_node(state: TutorState, profile_manager) -> dict:
    """
    Analyzes the conversation and updates the user's profile in the store.
    """
    print("\n--- Updating User Profile ---")
    
    profile_manager.invoke({"messages": state["messages"]})

    # Mark profile as updated for this turn.
    return {"profile_updated": True}


def prompt_update_node(state: TutorState, optimizer) -> dict:
    """
    Checks the conversation length and updates the user_instructions
    if the threshold (e.g., 10 messages) is met.
    """
    messages = state['messages']
    
    if len(messages) > 0 and len(messages) % 10 == 0:
        print("\n--- Checking for Prompt Optimization ---")
        prompt_to_improve = state['user_instructions']
        
        # Create the trajectory from the actual message objects
        recent_trajectory = (messages[-10:], None)
        trajectories = [recent_trajectory]
        
        updated_instructions = optimizer.invoke(
            {"trajectories": trajectories, "prompt": prompt_to_improve}
        )
        
        print("--- User Instructions Updated ---")
        return {
            "user_instructions": updated_instructions,
            "prompt_updated": True
        }

    return {}


def router(state: TutorState) -> str:
    """
    Determines the next step after the agent node runs.
    Checks for tool calls first, then for prompt updates.
    """
    last_message = state['messages'][-1]
    
    # 1. First, check for tool calls
    if isinstance(last_message, AIMessage) and last_message.tool_calls:
        return "tools"
        
    # 2. Next, update profile once per turn after AI reply
    if isinstance(last_message, AIMessage) and not state.get('profile_updated', False):
        return "profile_manager"

    # 3. Then, check if it's time to update the prompt
    if len(state['messages']) > 0 and len(state['messages']) % 10 == 0:
        return "prompt_updater"
    
        
    # 4. Otherwise, end the turn
    return END
