"""
Main LangGraph Agent for the AI Tutor.
"""

import os
import numpy as np
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.mongodb import MongoDBSaver
from pymongo import MongoClient

from utils import (
    User,
    TutorState,
    load_env_variables,
    initialize_llm,
    create_system_prompt,
    format_system_message,
    create_memory_tools,
    create_tools_list,
    create_tools_node,
    create_profile_manager,
    create_prompt_optimizer,
    agent_node,
    update_profile_node,
    prompt_update_node,
    router,
)


class AITutorAgent:
    """Main AI Tutor Agent class."""
    
    def __init__(
        self,
        db_uri: str = "",
        db_name: str = "AITutor",
        user_instructions: str = None,
        user_profile: User = None,
    ):
        """
        Initialize the AI Tutor Agent.
        
        Args:
            db_uri: MongoDB connection URI
            db_name: Database name
            user_instructions: User's custom instructions
            user_profile: User profile information
        """
        # Load environment variables
        load_env_variables()
        
        # Initialize LLM
        self.llm = initialize_llm()
        self.llm_with_tools = None
        
        # Configuration
        self.db_uri = db_uri
        self.db_name = db_name
        self.user_instructions = user_instructions or "Teach me programming"
        self.user = user_profile or User(
            name="Learner",
            age=0,
            skills=["Python", "Java", "GO"],
            bio=""
        )
        
        # Generate IDs
        self.user_id = np.random.randint(100)
        self.thread_id = np.random.randint(10)
        self.tutor_id = np.random.randint(110)
        
        # Initialize tools and services
        self.manage_memory_tool = None
        self.search_memory_tool = None
        self.store = None
        self.tools = None
        self.tools_node = None
        self.profile_manager = None
        self.optimizer = None
        self.prompt_template = None
        self.graph = None
        
    def setup_tools(self):
        """Set up memory tools and tools node."""
        (
            self.manage_memory_tool,
            self.search_memory_tool,
            self.store
        ) = create_memory_tools(self.db_uri, self.db_name)
        
        self.tools = create_tools_list(self.manage_memory_tool, self.search_memory_tool)
        self.tools_node = create_tools_node(self.tools)
        self.llm_with_tools = self.llm.bind_tools(tools=self.tools)
        
        print("✓ Tools initialized successfully!")
    
    def setup_profile_manager(self):
        """Set up the profile manager."""
        self.profile_manager = create_profile_manager(
            self.llm,
            self.user_id,
            self.store
        )
        print("✓ Profile manager initialized successfully!")
    
    def setup_prompt_optimizer(self):
        """Set up the prompt optimizer."""
        self.optimizer = create_prompt_optimizer(self.llm)
        print("✓ Prompt optimizer initialized successfully!")
    
    def setup_prompt_template(self):
        """Set up the system prompt template."""
        self.prompt_template = create_system_prompt(self.user_instructions)
        print("✓ Prompt template initialized successfully!")
    
    def build_graph(self):
        """Build and compile the LangGraph."""
        # Create the graph builder
        builder = StateGraph(TutorState)

        # Add the nodes with lambdas to capture self references
        builder.add_node(
            "agent",
            lambda state: agent_node(state, self.llm_with_tools, self.prompt_template, self.user)
        )
        builder.add_node(
            "profile_manager",
            lambda state: update_profile_node(state, self.profile_manager)
        )
        builder.add_node("tools", self.tools_node)
        builder.add_node(
            "prompt_updater",
            lambda state: prompt_update_node(state, self.optimizer)
        )

        # Add edges
        builder.add_edge(START, "agent")

        builder.add_conditional_edges(
            "agent",
            router,
            {
                "tools": "tools",
                "profile_manager": "profile_manager",
                "prompt_updater": "prompt_updater",
                END: END
            }
        )

        builder.add_edge("tools", "agent")
        builder.add_edge("profile_manager", "agent")
        builder.add_edge("prompt_updater", "agent")

        # Create the checkpointer
        client = MongoClient(self.db_uri)
        checkpointer = MongoDBSaver(
            client=client,
            db_name=self.db_name,
            checkpoint_collection_name="Checkpointer"
        )

        # Compile the graph
        self.graph = builder.compile(checkpointer=checkpointer)
        print("✓ Graph compiled successfully!")
    
    def initialize(self):
        """Initialize all components of the agent."""
        print("\n--- Initializing AI Tutor Agent ---")
        self.setup_tools()
        self.setup_profile_manager()
        self.setup_prompt_optimizer()
        self.setup_prompt_template()
        self.build_graph()
        print("\n✓ AI Tutor Agent initialized successfully!\n")
    
    def visualize_graph(self):
        """Visualize the graph."""
        if self.graph is None:
            print("Graph not initialized. Call initialize() first.")
            return
        
        print("\n--- Graph Visualization (ASCII) ---")
        print(self.graph.get_graph().draw_ascii())
        print("\n--- Graph Visualization (Mermaid) ---")
        print(self.graph.get_graph().draw_mermaid())
    
    def stream_conversation(self, user_input: str, is_first_message: bool = False):
        """
        Stream conversation with the agent.
        
        Args:
            user_input: User's input message
            is_first_message: Whether this is the first message
        
        Yields:
            AI response
        """
        config = {"configurable": {"thread_id": self.thread_id}}
        
        if is_first_message:
            formatted_message = format_system_message(
                self.prompt_template,
                "",
                self.user,
                self.user_instructions
            )
            initial_inputs = {
                "messages": [HumanMessage(content=user_input)],
                "user_profile": self.user,
                "user_instructions": self.user_instructions,
                "system_instructions": formatted_message,
                "prompt_updated": True
            }
            
            for event in self.graph.stream(initial_inputs, config=config):
                for key, value in event.items():
                    if key == "agent" and value.get("messages"):
                        ai_message = value['messages'][-1]
                        if not ai_message.tool_calls:
                            yield ai_message.content
        else:
            subsequent_inputs = {"messages": [HumanMessage(content=user_input)]}
            
            for event in self.graph.stream(subsequent_inputs, config=config):
                for key, value in event.items():
                    if key == "agent" and value.get("messages"):
                        ai_message = value['messages'][-1]
                        if ai_message.tool_calls:
                            tool_call = ai_message.tool_calls[0]
                            yield f"(Calling Tool: {tool_call['name']})"
                        else:
                            yield ai_message.content
    
    def run_interactive(self):
        """Run the agent in interactive mode."""
        print("Tutor is ready. Let's start with your first question. Type 'quit' to exit.\n")
        
        first_input = input("You: ")
        if first_input.lower() not in ["quit", "exit"]:
            for response in self.stream_conversation(first_input, is_first_message=True):
                print(f"Tutor: {response}")
            
            while True:
                user_input = input("\nYou: ")
                if user_input.lower() in ["quit", "exit"]:
                    print("Tutor: Goodbye!")
                    break
                
                for response in self.stream_conversation(user_input, is_first_message=False):
                    print(f"Tutor: {response}")


if __name__ == "__main__":
    # Example usage
    agent = AITutorAgent(
        db_uri=os.getenv("MONGODB_URI", ""),
        db_name="AITutor",
        user_instructions="Teach me Python programming from basics to advanced",
        user_profile=User(
            name="John Doe",
            age=25,
            skills=["Python", "Java"],
            bio="Aspiring software engineer"
        )
    )
    
    # Initialize the agent
    agent.initialize()
    
    # Visualize the graph
    agent.visualize_graph()
    
    # Run the agent in interactive mode
    agent.run_interactive()
