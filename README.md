# 🤖 Python AI Agents Lab

A hands-on repository for learning and experimenting with **AI Agents, Agent Skills, MCP, Tool Calling, and Multi-Agent Systems** using Python and locally running LLMs.

The goal of this repository is to understand how AI agents work internally and gradually build more advanced agentic applications.

## 🧠 Current Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Ollama | Run LLMs locally |
| Qwen3 0.6B | Current local AI model |
| MCP | Connect agents to external tools and services |
| Agent Skills | Provide reusable instructions and domain knowledge |
| Asyncio | Build asynchronous agent workflows |
| Git | Version control |

## 📁 Project Structure

```text
python-agents/
│
├── venv/
│   └── Python virtual environment
│
├── skills/
│   └── insurance-claim-review/
│       └── SKILL.md
│
├── agent.py
├── claims_server.py
├── README.md
└── requirements.txt
```

## 🚀 Getting Started

### 1. Prerequisites

Install:

- Python 3.10 or newer
- [Ollama](https://ollama.com/)
- Git

### 2. Download the model

```bash
ollama pull qwen3:0.6b
```

Check the installed models:

```bash
ollama list
```

### 3. Create and activate virtual environment

```bash
python -m venv venv

venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install ollama "mcp<2"
```

### 5. Run an agent

```bash
python agent.py
```

Make sure Ollama is running before starting the agent.

---

## 📚 Learning Roadmap

This repository explores the following concepts through practical examples.

### 1. Basic AI Agents

- What is an AI agent?
- LLMs vs AI agents
- How agents reason and act
- User input and model responses
- Agent execution loops

### 2. Tool Calling

- What are tools?
- How an LLM decides to call a tool
- Function calling
- Passing arguments to tools
- Executing tools using Python
- Returning tool results to the LLM

### 3. MCP (Model Context Protocol)

- MCP architecture
- MCP clients and servers
- Creating MCP servers
- Exposing Python functions as MCP tools
- Connecting agents to MCP servers
- Calling external tools through MCP

### 4. Agent Skills

- What are Agent Skills?
- Creating reusable `SKILL.md` files
- Loading skills dynamically
- Skill instructions and task execution
- Using skills with MCP tools
- Creating domain-specific skills

### 5. Multi-Agent Systems

- What are multi-agent systems?
- Manager and worker agents
- Sequential agent execution
- Parallel agent execution
- Task planning and delegation
- Agent communication
- Result aggregation
- Final report generation

### 6. Advanced Agent Architecture

- ReAct agents
- ReWOO agents
- Planner and executor architecture
- Hierarchical agents
- Dynamic task decomposition
- Human-in-the-loop
- Agent memory management
- Error handling and retries

### 7. Production-Level Concepts

- Agent observability
- Monitoring and
