# 🤖 LangGraph AI Tutor Agent

> A production-ready, enterprise-grade LangGraph agent for personalized AI tutoring with advanced memory management, dynamic prompt optimization, and persistent state management using MongoDB.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

---

## 📋 Table of Contents

- [Overview](#overview)
- [ What's Special](#whats-special)
- [ Technologies Used](#technologies-used)
- [ Project Structure](#project-structure)
- [ System Architecture](#system-architecture)
- [ Quick Start](#quick-start)
- [ Detailed Usage](#detailed-usage)
- [ Configuration](#configuration)
- [ API Reference](#api-reference)
- [ How It Works](#how-it-works)
- [ Best Practices](#best-practices)
- [ Troubleshooting](#troubleshooting)


---

## Overview

**LangGraph AI Tutor Agent** is an intelligent tutoring system that combines cutting-edge language models with sophisticated agent orchestration. It provides personalized, adaptive learning experiences with long-term memory capabilities and intelligent prompt optimization.

This project transforms the traditional chatbot paradigm into an agentic system where the AI tutor:
- **Remembers** past interactions and learner profiles
- **Adapts** teaching strategies based on conversation patterns
- **Researches** real-time information when needed
- **Manages** complex multi-turn reasoning workflows

---

## ✨ What's Special

### 🧠 Intelligent Memory Architecture
- **Long-term Memory**: MongoDB-backed persistent storage of user interactions
- **Short-term Memory**: In-conversation context management with the LangMem SDK
- **Profile Learning**: Automatic user profile updates based on conversation patterns
- **Memory Optimization**: Intelligent memory querying and summarization

### 🎯 Adaptive Learning System
- **Dynamic Prompts**: System instructions that evolve with the conversation
- **Gradient-based Optimization**: Uses prompt optimization algorithms to improve teaching effectiveness
- **Adaptive Routing**: Intelligent decision-making about when to use tools, update profiles, or optimize prompts
- **Conversation-aware States**: Full conversation context availability for decision-making

### 🔄 Enterprise-Grade State Management
- **MongoDB Checkpointing**: Full conversation recovery and resumption capabilities
- **Thread-based Sessions**: Isolated conversation threads for parallel interactions
- **Stateful Graph Execution**: LangGraph's checkpointer ensures no data loss
- **Asynchronous Streaming**: Efficient response generation with streaming support

### 🛠️ Composable Tool Integration
- **Web Search**: Real-time research with Tavily Search
- **Memory Tools**: Create, update, delete, and search conversation memories
- **Extensible Design**: Easy to add custom tools and integrations
- **Tool Calling**: GPT-4 native tool use for reliable function invocation

### 📊 Advanced Graph Orchestration
- **Multi-node Graph**: Specialized nodes for different responsibilities
- **Conditional Routing**: Intelligent edge decisions based on conversation state
- **Tool Execution**: Automatic tool invocation and result integration
- **Visualization**: Built-in graph visualization (ASCII and Mermaid)

---

## 🛠️ Technologies Used

### Core Framework
| Technology | Purpose | Version |
|-----------|---------|---------|
| **LangGraph** | Agent orchestration & state management | Latest |
| **LangChain** | LLM framework & building blocks | 0.1+ |
| **LangMem** | Memory management & optimization | Latest |

### AI & LLM
| Technology | Purpose |
|-----------|---------|
| **OpenAI GPT-4o** | Primary language model for tutoring |
| **LangSmith** | Tracing, debugging, and monitoring |
| **OpenAI Embeddings** | Text-embedding-3-small for semantic search |

### Data & Storage
| Technology | Purpose |
|-----------|---------|
| **MongoDB** | Persistent storage for memories & checkpoints |
| **PyMongo** | Python MongoDB driver |

### External APIs
| Technology | Purpose |
|-----------|---------|
| **Tavily Search** | Real-time web search capability |
| **OpenAI API** | LLM and embedding services |

### Development Tools
| Technology | Purpose |
|-----------|---------|
| **Pydantic** | Data validation & modeling |
| **Python-dotenv** | Environment configuration |
| **Type Hints** | Full type safety with typing |

---

## 📦 Project Structure

```
.
├── agent/
│   ├── utils/
│   │   ├── __init__.py              # Package exports & initialization
│   │   ├── schema.py                # Pydantic models (User, schemas)
│   │   ├── state.py                 # LangGraph state definition (TutorState)
│   │   ├── tools.py                 # Tool definitions & creation
│   │   ├── nodes.py                 # Graph node implementations
│   │   └── utils.py                 # Utility helpers & factories
│   └── agent.py                     # Main AITutorAgent orchestrator
├── chatbot.ipynb                    # Original notebook (reference)
├── .env.example                     # Environment template
├── langraph.json                    # LangGraph configuration
├── requirements.txt                 # Python dependencies
└── README.md                        # This file

```

### Directory Breakdown

#### `agent/utils/`
Modular utilities for clean separation of concerns:

- **schema.py** (45 lines): Pydantic models for data validation
  - `User`: Profile with name, age, skills, bio
  
- **state.py** (28 lines): Graph state definition
  - `TutorState`: Extends MessagesState with instructions & metadata
  
- **tools.py** (78 lines): Tool implementations
  - `web_search()`: Tavily-powered research
  - `create_memory_tools()`: MongoDB memory backend
  - `create_tools_list()`: Tool aggregation
  - `create_tools_node()`: Graph integration
  
- **nodes.py** (92 lines): Graph node logic
  - `agent_node()`: Main LLM execution with prompt injection
  - `update_profile_node()`: User profile persistence
  - `prompt_update_node()`: Dynamic prompt optimization
  - `router()`: Conditional edge routing
  
- **utils.py** (88 lines): Factory functions & helpers
  - Environment loading
  - LLM initialization
  - Prompt template creation
  - Profile & optimizer setup

#### `agent/agent.py` (280 lines)
Main orchestrator class:
- `AITutorAgent`: Complete agent lifecycle management
- Setup methods for each component
- Graph compilation & checkpointing
- Interactive execution & streaming

---

## 🏗️ System Architecture

### Data Flow Diagram

```
┌─────────────┐
│   User      │
│   Input     │
└──────┬──────┘
       │
       ▼
┌──────────────────────┐
│   Agent Node         │
│  - LLM Inference     │
│  - Prompt Injection  │
│  - Tool Calls        │
└────┬─────────┬───────┘
     │         │
     │         ▼
     │    ┌─────────────────┐
     │    │  Router Node    │
     │    │  - Has Tools?   │
     │    │  - Update Prof? │
     │    │  - Optimize?    │
     │    └────┬────┬────┬──┘
     │         │    │    │
     │         ▼    ▼    ▼
     │    ┌────────────────────────────┐
     │    │   Conditional Nodes        │
     │    │ ┌─────────┐ ┌─────┐ ┌────┐│
     │    │ │ Tools   │ │Prof │ │Opt ││
     │    │ └────┬────┘ └──┬──┘ └─┬──┘│
     │    └──────┼─────────┼──────┼───┘
     │           │         │      │
     └───────────┴─────────┴──────┘
            (Loop back to Agent)
                    │
                    ▼
              ┌──────────────┐
              │   MongoDB    │
              │ - Checkpts   │
              │ - Memory     │
              │ - Profile    │
              └──────────────┘
```

### Key Components

1. **Agent Node**: Core LLM inference with dynamic system prompts
2. **Router**: Intelligent conditional routing based on conversation state
3. **Tools Node**: Executes web search and memory operations
4. **Profile Manager**: Updates & tracks user learning profile
5. **Prompt Optimizer**: Enhances system instructions every ~10 messages
6. **MongoDB Backend**: Persistent storage for all states

---

## ⚙️ Installation

### Prerequisites

- **Python**: 3.10 or higher
- **MongoDB**: Running instance (local or cloud)
- **API Keys**:
  - OpenAI API key
  - LangSmith API key (optional, for tracing)
  - Tavily API key (for web search)

### Step-by-Step Setup

#### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/langgraph-ai-tutor.git
cd langgraph-ai-tutor
```

#### 2. Create Virtual Environment
```bash
# Using venv
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Or using conda
conda create -n ai-tutor python=3.10
conda activate ai-tutor
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Configure Environment
```bash
# Copy the example file
cp .env.example .env

# Edit .env with your credentials
# Required:
#   - OPENAI_API_KEY
#   - TAVILY_API_KEY
#   - MONGODB_URI
# Optional:
#   - LANGSMITH_API_KEY (for tracing)
```

#### 5. Verify Installation
```bash
python -c "from agent.agent import AITutorAgent; print('✓ Installation successful!')"
```

---

## 🚀 Quick Start

### Basic Example

```python
from agent.agent import AITutorAgent
from agent.utils import User
import os

# Initialize agent with custom configuration
agent = AITutorAgent(
    db_uri=os.getenv("MONGODB_URI", "mongodb://localhost:27017"),
    db_name="AITutor",
    user_instructions="Help me master Python programming and web development",
    user_profile=User(
        name="Alice Johnson",
        age=22,
        skills=["JavaScript", "HTML", "CSS"],
        bio="Computer Science student interested in full-stack development"
    )
)

# Initialize all components
agent.initialize()

# View the graph structure
agent.visualize_graph()

# Start interactive session
agent.run_interactive()
```

### Output
```
--- Initializing AI Tutor Agent ---
✓ Tools initialized successfully!
✓ Profile manager initialized successfully!
✓ Prompt optimizer initialized successfully!
✓ Prompt template initialized successfully!
✓ Graph compiled successfully!

✓ AI Tutor Agent initialized successfully!

--- Graph Visualization (ASCII) ---
[Graph structure displayed]

Tutor is ready. Let's start with your first question. Type 'quit' to exit.

You: How do I get started with Python?
Tutor: [Personalized response based on profile...]
You: quit
Tutor: Goodbye!
```

---

## 📖 Detailed Usage

### Interactive Tutoring Session

```python
from agent.agent import AITutorAgent
from agent.utils import User

# 1. Create agent instance
agent = AITutorAgent(
    db_uri="mongodb://localhost:27017",
    user_instructions="Teach me data structures and algorithms",
    user_profile=User(
        name="Bob",
        age=24,
        skills=["Python", "Java"],
        bio="Software engineer preparing for interviews"
    )
)

# 2. Initialize (happens once)
agent.initialize()

# 3. Run interactive mode
agent.run_interactive()
```

### Programmatic Conversation

```python
# Stream responses programmatically
agent = AITutorAgent(db_uri="mongodb://localhost:27017")
agent.initialize()

# First message
print("Starting conversation...")
for response in agent.stream_conversation(
    "What are the time complexities of different sorting algorithms?",
    is_first_message=True
):
    print(f"Tutor: {response}")

# Follow-up messages
for response in agent.stream_conversation(
    "Can you explain quicksort in detail?",
    is_first_message=False
):
    print(f"Tutor: {response}")
```

### Batch Processing

```python
# Process multiple learners
learners = [
    User(name="Alice", age=20, skills=["Python"], bio="Beginner"),
    User(name="Bob", age=25, skills=["Python", "Java"], bio="Intermediate"),
    User(name="Charlie", age=30, skills=["Python", "Java", "C++"], bio="Advanced"),
]

for learner in learners:
    agent = AITutorAgent(
        db_uri="mongodb://localhost:27017",
        user_profile=learner
    )
    agent.initialize()
    
    # Personalized tutoring for each learner
    for response in agent.stream_conversation("Teach me OOP", is_first_message=True):
        print(f"{learner.name}'s Tutor: {response}")
```

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file (copy from `.env.example`):

```bash
# OpenAI Configuration (Required)
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
OPENAI_MODEL=gpt-4o

# API Keys (Required)
TAVILY_API_KEY=tvly-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
LANGSMITH_API_KEY=ls_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# MongoDB Configuration (Required)
MONGODB_URI=mongodb://localhost:27017
MONGODB_DB_NAME=AITutor
MONGODB_COLLECTION_NAME=Long_Term_memory
MONGODB_CHECKPOINT_COLLECTION=Checkpointer

# Optional Settings
LOG_LEVEL=INFO
MAX_TOKENS=5000
```

### MongoDB Collections

The agent automatically manages these collections:

| Collection | Purpose | Structure |
|-----------|---------|-----------|
| `Long_Term_memory` | Conversation & memory storage | LangMem compatible |
| `Checkpointer` | Graph execution checkpoints | LangGraph state snapshots |
| `users/{user_id}/profile` | User profile & learning data | JSON user profile |

### LangGraph Configuration

Edit `langraph.json` to customize:

```json
{
  "langgraph_api_version": "1.0",
  "graph": { /* node definitions */ },
  "checkpointer": { /* MongoDB config */ },
  "state": { /* TutorState schema */ }
}
```

---

## 📚 API Reference

### AITutorAgent Class

#### Constructor
```python
AITutorAgent(
    db_uri: str = "",
    db_name: str = "AITutor",
    user_instructions: str = None,
    user_profile: User = None
) -> AITutorAgent
```

#### Methods

| Method | Purpose | Returns |
|--------|---------|---------|
| `initialize()` | Set up all components | `None` |
| `setup_tools()` | Initialize tool suite | `None` |
| `setup_profile_manager()` | Initialize profile tracking | `None` |
| `setup_prompt_optimizer()` | Initialize prompt optimization | `None` |
| `setup_prompt_template()` | Initialize prompt template | `None` |
| `build_graph()` | Build and compile LangGraph | `None` |
| `visualize_graph()` | Display graph structure | `None` |
| `stream_conversation(text, is_first_message)` | Stream responses | `Generator[str]` |
| `run_interactive()` | Launch interactive mode | `None` |

### User Schema

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str              # User's name
    age: int              # User's age
    skills: List[str]     # Programming skills
    bio: str              # Background/bio
```

### TutorState

```python
class TutorState(MessagesState):
    system_instructions: str      # Full system prompt
    user_instructions: str        # User's teaching requests
    user_profile: User           # User profile object
    prompt_updated: bool         # Flag for prompt updates
    profile_updated: bool        # Flag for profile updates
    messages: List[AnyMessage]   # Conversation messages
```

---

## 🧠 How It Works

### Conversation Flow

```
1. USER INPUT
   └─> HumanMessage enters graph
   
2. AGENT NODE
   ├─> Load/format system prompt
   ├─> Call GPT-4o with conversation history
   ├─> Receive AIMessage (possibly with tool_calls)
   └─> Return response
   
3. ROUTER NODE
   ├─> Check: Does AIMessage have tool_calls?
   │   Yes → Route to TOOLS NODE
   ├─> Check: Should update user profile?
   │   Yes → Route to PROFILE MANAGER
   ├─> Check: Should optimize prompt (every ~10 messages)?
   │   Yes → Route to PROMPT UPDATER
   └─> No → END (return to user)
   
4. CONDITIONAL NODES (if needed)
   ├─> TOOLS: Execute web search or memory operations
   ├─> PROFILE: Analyze conversation, update user profile
   └─> PROMPT: Gradient-based optimization of system prompt
   
5. LOOP BACK to AGENT NODE
   └─> Incorporate tool results/updates
```

### Memory Architecture

```
User Input ──┐
             ├──> Short-term Memory (Current Conversation)
             │    └─> In-context learning & decisions
             │
Session ────┬──> Long-term Memory (MongoDB)
            │    ├─> User Profile (skills, preferences)
            │    ├─> Memory Store (past interactions)
            │    └─> Checkpoints (recovery points)
            │
Thread ─────┴──> Isolated Conversation Context
             └─> Allows parallel sessions
```

### Prompt Optimization Process

```
Original Prompt
    │
    ├─> Collect last 10 messages
    ├─> Evaluate performance
    ├─> Use gradient-based optimization
    ├─> Suggest improved instructions
    └─> Update state for next turns
```

---

## 💡 Best Practices

### Performance Optimization

1. **Memory Pruning**
   ```python
   # Limit message history for better performance
   # Implement in-conversation summarization
   recent_messages = messages[-50:]  # Keep last 50
   ```

2. **Batch Processing**
   ```python
   # Process multiple learners in parallel with unique thread_ids
   # Avoid blocking I/O with streaming
   ```

3. **Prompt Tuning**
   ```python
   # Adjust optimization frequency based on needs
   # Start with every 10 messages, adjust empirically
   ```

### Production Deployment

1. **Error Handling**
   ```python
   try:
       agent.initialize()
   except ConnectionError:
       logger.error("MongoDB connection failed")
       # Implement fallback strategies
   ```

2. **Monitoring**
   - Use LangSmith for tracing (set `LANGSMITH_API_KEY`)
   - Monitor API usage and rate limits
   - Log performance metrics

3. **Scaling**
   - Use MongoDB Atlas for cloud deployment
   - Implement connection pooling
   - Use unique thread_ids for parallel conversations

### Security

1. **API Keys**
   - Never commit `.env` files
   - Use environment variable management
   - Rotate keys regularly

2. **Data Privacy**
   - Implement MongoDB authentication
   - Use encrypted connections (MongoDB+SRV)
   - Regular backups of conversation data

---

## 🐛 Troubleshooting

### MongoDB Connection Issues

**Problem**: `ConnectionFailure: [Errno 61] Connection refused`

**Solutions**:
```bash
# 1. Verify MongoDB is running
mongosh  # Connect to MongoDB shell

# 2. Check MONGODB_URI format
# Correct: mongodb://localhost:27017
# Correct: mongodb+srv://user:pass@cluster.mongodb.net

# 3. Verify network connectivity
ping localhost
```

### Missing API Keys

**Problem**: `APIConnectionError: Trying to reach OpenAI but got "Connection Error"`

**Solutions**:
```python
# 1. Verify keys in .env
cat .env | grep API

# 2. Check key validity
python -c "from langchain_openai import ChatOpenAI; ChatOpenAI().invoke('test')"

# 3. Check quota on API dashboard
```

### Memory Tool Failures

**Problem**: `OperationFailure: not authorized on database`

**Solutions**:
```bash
# 1. Verify MongoDB user permissions
# Ensure user has readWrite access to AITutor database

# 2. Check collection existence
# MongoDB auto-creates, but verify with:
# db.Long_Term_memory.stats()

# 3. Verify embeddings service
# Check OpenAI embedding model availability
```

### Slow Responses

**Problem**: Agent takes too long to respond

**Solutions**:
```python
# 1. Check message history size
print(len(state['messages']))  # Keep < 100 for performance

# 2. Reduce model size/tokens
agent.llm.max_tokens = 2000  # Reduce from 5000

# 3. Monitor API latency
# Use LangSmith for detailed tracing

# 4. Optimize prompt template
# Shorter prompts = faster inference
```

### Tool Failures

**Problem**: Web search or memory tools fail

**Solutions**:
```python
# 1. Test Tavily access
from langchain_tavily import TavilySearch
search = TavilySearch(api_key=os.getenv("TAVILY_API_KEY"))
search.invoke("test query")

# 2. Test MongoDB memory
store.get("test_key")

# 3. Verify tool binding
print(agent.llm_with_tools)  # Check tool count
```

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. **Code Style**: Follow PEP 8 with [Black](https://github.com/psf/black)
   ```bash
   pip install black
   black agent/
   ```

2. **Testing**: Add tests for new features
   ```bash
   pytest tests/
   ```

3. **Documentation**: Include docstrings and update README
   ```python
   def my_function(param: str) -> str:
       """Brief description.
       
       Args:
           param: Parameter description
           
       Returns:
           Return value description
       """
   ```

4. **Commits**: Use clear, descriptive commit messages
   ```bash
   git commit -m "feat: add new tool for knowledge graphs"
   ```

---

## 🙏 Acknowledgments

- **LangChain** & **LangGraph**: Framework and orchestration
- **OpenAI**: GPT-4o model and embeddings
- **MongoDB**: Persistent state management
- **LangMem**: Memory optimization and management

---

## 📧 Support

- 📖 **Documentation**: Check the README sections above
- 🐛 **Issues**: Open an issue on GitHub
- 💬 **Discussions**: Start a discussion for questions
- 📮 **Email**: [your-email@example.com](mailto:your-email@example.com)

---

**Made with ❤️ for personalized AI tutoring**
