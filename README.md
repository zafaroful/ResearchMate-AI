
# ResearchMate AI

### Intelligent Research Assistant Powered by LangGraph

![Python](https://img.shields.io/badge/Python-3.13-blue)
![LangGraph](https://img.shields.io/badge/LangGraph-Agent-orange)
![OpenAI](https://img.shields.io/badge/OpenAI-API-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-red)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue)
![Testing](https://img.shields.io/badge/Testing-Pytest-brightgreen)

## 1. Project Overview

ResearchMate AI is an intelligent AI-powered research assistant developed using Python, LangGraph, LangChain, OpenAI, SQLite, and Streamlit.

The system is designed to assist users in conducting structured research by planning research tasks, retrieving relevant information from multiple tools, evaluating available evidence, and generating responses with source references.

Unlike a conventional chatbot, ResearchMate AI uses a graph-based agent workflow that supports conditional decision-making, persistent conversation state, tool execution, and graceful error recovery.

This project was developed as part of a Software Engineering Internship technical assessment.

## 2. Project Objectives

- Develop a functional AI research assistant using LangGraph.
- Implement a structured, multi-node agent workflow.
- Integrate multiple research tools.
- Maintain conversation context across multiple interactions.
- Implement persistent conversation memory.
- Generate evidence-based responses with source references.
- Handle research and application errors gracefully.
- Provide a professional and user-friendly web interface.

## 3. Key Features

### Intelligent Research Planning

The Planner node analyses user questions, identifies research topics, resolves follow-up questions, and generates relevant search queries.

### Multiple Research Tools

The system integrates two research tools:

- Web Search Simulation: retrieves information from a prepared web research dataset.
- Document Retrieval: searches locally stored research documents.

Both tools return structured findings with source references.

### Conditional Agent Workflow

LangGraph conditional edges allow the agent to decide whether to perform additional research, retry insufficient research, or generate a direct response using existing context.

### Persistent Conversation Memory

SQLite stores conversation state and research information, allowing users to restore previous conversations after restarting the application.

### Multi-Turn Conversation

Users can ask follow-up questions without repeating the original research topic.

### Source Attribution

Research responses include references obtained from the available research datasets.

### Graceful Error Handling

The application handles:

- Missing research datasets.
- Invalid tool requests.
- Empty research queries.
- Insufficient research evidence.
- Research tool failures.
- API request failures.
- Research retry limits.

### Interactive Research Interface

The Streamlit application provides:

- Interactive chatbot interface.
- Conversation session management.
- Conversation restoration.
- Agent workflow execution status.
- Research plan visualisation.
- Research tool tracking.
- Source references.
- Retrieved evidence viewer.
- Research attempt statistics.
- Error and warning messages.

## 4. Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3.13 | Main programming language |
| LangGraph | Agent workflow orchestration |
| LangChain | AI model and tool integration |
| OpenAI API | Research planning and response generation |
| GPT-4.1-mini | Configured AI language model |
| SQLite | Persistent conversation storage |
| Streamlit | Web application interface |
| Pydantic | Structured model output |
| Python Dotenv | Environment configuration |
| Pytest | Automated software testing |
| Mermaid | Architecture diagram |
| Git | Version control |
| GitHub | Source code repository |

## 5. System Architecture

ResearchMate AI uses a graph-based architecture consisting of four main nodes.

![ResearchMate AI Architecture](docs/architecture.png)

### Agent Nodes

| Node | Responsibility |
|------|----------------|
| Planner | Analyses questions and generates research plans |
| Researcher | Executes research tools and collects evidence |
| Evaluator | Evaluates findings and determines whether additional research is required |
| Responder | Generates the final response with source references |

### Workflow

1. The user submits a research question.
2. The Planner analyses the question and conversation context.
3. A conditional edge determines whether research is required.
4. The Researcher executes the available research tools.
5. The Evaluator checks the collected evidence.
6. If evidence is insufficient, the agent may perform additional research.
7. The Responder generates an answer using the available evidence.
8. Conversation state is saved through the SQLite checkpointer.

### Conditional Routing

The workflow contains two main conditional routing mechanisms:

- Planner routing: perform research or generate a direct response.
- Evaluator routing: retry research or proceed to the Responder.

Research retries are bounded to prevent infinite execution loops.

## 6. State Management

The application extends LangGraph MessagesState to manage conversation history and research information.

| State Field | Description |
|-------------|-------------|
| messages | Conversation history |
| topic | Current research topic |
| research_plan | Planned research queries |
| research_results | Retrieved research findings |
| sources | Retrieved source references |
| needs_research | Determines whether research is required |
| sufficient_information | Indicates minimum evidence availability |
| retry_count | Number of research attempts |
| errors | Recorded execution errors |
| tools_used | Executed research tools |
| final_answer | Generated response |

Conversation state is persisted using LangGraph's SQLite checkpointer and identified by a unique thread ID.

## 7. Research Tools

### Tool 1: Web Search Simulation

File: tools/web_search.py

The tool searches a prepared JSON dataset containing research summaries and reference URLs.

The implementation uses keyword-based retrieval and relevance ranking.

This is a simulated web search tool and does not access the live internet.

### Tool 2: Document Retrieval

File: tools/document_search.py

The tool retrieves information from locally stored research notes.

The implementation searches document titles, content, and keywords to identify relevant findings.

### Tool Calling Mechanism

The research tools are registered using LangChain's tool decorator and executed through a central tool registry.

The Researcher node dynamically invokes registered tools using their names and generated research queries.

Both tools return structured findings containing:

- Title
- Content
- Source
- Tool name

## 8. Project Structure

```text
ResearchMate-AI/
│
├── .streamlit/
│   └── config.toml
│
├── agent/
│   ├── __init__.py
│   ├── graph.py
│   ├── memory.py
│   ├── nodes.py
│   └── state.py
│
├── data/
│   ├── research_documents.json
│   └── web_sources.json
│
├── docs/
│   ├── architecture.mmd
│   ├── architecture_styled.mmd
│   └── architecture.png
│
├── tests/
│   ├── __init__.py
│   ├── test_agent.py
│   ├── test_app.py
│   ├── test_memory.py
│   ├── test_state.py
│   └── test_tools.py
│
├── tools/
│   ├── __init__.py
│   ├── document_search.py
│   ├── retrieval.py
│   └── web_search.py
│
├── .env.example
├── .gitignore
├── app.py
├── config.py
├── main.py
├── README.md
└── requirements.txt
```

## 9. Installation and Setup

### Prerequisites

Before running the application, ensure that the following are available:

- Python 3.13 or a compatible Python version.
- Git.
- OpenAI API key with sufficient API access.
- Internet connection for OpenAI API requests.
- Visual Studio Code or another suitable development environment.

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ResearchMate-AI.git
cd ResearchMate-AI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

If a network timeout occurs:

```bash
python -m pip install -r requirements.txt --timeout 300 --retries 10
```

### Step 5: Configure Environment Variables

Create a `.env` file using the provided `.env.example` file.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

macOS or Linux:

```bash
cp .env.example .env
```

Configure the following variables:

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4.1-mini
DATABASE_PATH=research_memory.db
MAX_RESEARCH_RETRIES=2
```

Replace the placeholder API key with your actual OpenAI API key.

API requests may incur usage charges.

Never commit the `.env` file or expose private API credentials.

## 10. Running the Application

### Option 1: Streamlit Web Interface

```bash
python -m streamlit run app.py
```

Open the following URL:

http://localhost:8501

### Option 2: Terminal Application

```bash
python main.py
```

The terminal application supports:

| Command | Description |
|---------|-------------|
| /history | Display conversation history |
| /new | Start a new conversation |
| exit | Close the application |
| quit | Close the application |

## 11. Example Research Queries

The current research datasets contain demonstration information covering:

- Artificial intelligence in healthcare.
- Renewable energy.
- Cybersecurity.
- Machine learning.

Example questions:

```text
What are the benefits of artificial intelligence in healthcare?

What are its disadvantages?

Summarise our discussion in three points.

What sources did you use?

What are the benefits and challenges of renewable energy?

Explain common cybersecurity threats.
```

Follow-up questions demonstrate the agent's ability to maintain conversation context.

## 12. Conversation Persistence

ResearchMate AI uses SQLite to maintain persistent conversation state.

To demonstrate persistence:

1. Start the application.
2. Submit a research question.
3. Record the current session ID.
4. Stop the application.
5. Restart the application.
6. Restore the same session ID.
7. Continue the conversation using a follow-up question.

The SQLite database is automatically generated during application usage.

Different session IDs maintain independent conversation histories.

The database remains local and is excluded from version control.

## 13. Error Handling

The application implements graceful error recovery.

| Error Scenario | System Behaviour |
|----------------|------------------|
| Missing web dataset | Continue using document retrieval |
| Missing local dataset | Continue using simulated web search |
| No matching evidence | Display insufficient-information message |
| Invalid tool | Return a structured error |
| Empty input | Prevent invalid research requests |
| API failure | Display a friendly error message |
| Retry limit reached | Stop additional research attempts |

The system is designed to continue operating where possible rather than terminate unexpectedly.

## 14. Software Testing

ResearchMate AI uses Pytest to verify core functionality, reliability, state persistence, and frontend behaviour.

### Automated Test Coverage

| Test File | Number of Tests |
|-----------|-----------------|
| test_state.py | 3 |
| test_tools.py | 7 |
| test_agent.py | 10 |
| test_memory.py | 3 |
| test_app.py | 5 |
| Total | 28 |

### Run All Tests

```bash
python -m pytest tests/ -v
```

### Run Individual Test Files

```bash
python -m pytest tests/test_state.py -v
python -m pytest tests/test_tools.py -v
python -m pytest tests/test_agent.py -v
python -m pytest tests/test_memory.py -v
python -m pytest tests/test_app.py -v
```

The automated test suite uses mocked AI responses and temporary databases where appropriate to avoid unnecessary API charges and protect existing conversation data.

### Manual System Testing

Manual testing covers:

- Research question submission.
- Multi-turn conversation.
- Conditional workflow routing.
- Research tool execution.
- Source attribution.
- Conversation restoration after restart.
- Session isolation.
- Insufficient evidence handling.
- Tool failure recovery.

## 15. Design Decisions and Trade-Offs

### LangGraph

LangGraph was selected because it provides explicit agent workflows, shared state management, conditional edges, and checkpoint-based persistence.

### SQLite

SQLite was selected because it provides lightweight local persistence without requiring a separate database server.

However, a production multi-user application may require a more scalable database and authentication controls.

### Simulated Web Search

Simulated web search reduces external API dependencies and provides predictable demonstration results.

The limitation is that the agent cannot retrieve live or continuously updated internet information.

### Keyword-Based Retrieval

Keyword matching provides a simple and efficient retrieval mechanism without requiring embeddings or vector databases.

However, it may miss semantically related information or retrieve irrelevant documents containing overlapping keywords.

### Evidence Evaluation

The initial implementation uses a minimum-result heuristic to determine whether sufficient evidence is available.

This keeps the workflow straightforward but does not guarantee source accuracy, relevance, or completeness.

### Streamlit

Streamlit provides a lightweight Python-based web interface that allows the project to focus on AI agent functionality instead of complex frontend development.

## 16. Development Challenge and Solution

One challenge encountered during development was a file path error in Streamlit's automated testing framework.

The original test implementation used a relative path when loading app.py. Streamlit resolved the path relative to the tests directory, resulting in a FileNotFoundError.

The issue was addressed using Python's pathlib module to determine the absolute project directory and application file path.

This approach improves portability and ensures that the frontend tests can locate the application correctly.

## 17. Current Limitations

- Web search is simulated rather than live.
- Research datasets contain a limited number of demonstration topics.
- Keyword-based retrieval has limited semantic understanding.
- Evidence evaluation uses a simple heuristic.
- The application requires a valid OpenAI API key.
- Conversation navigation is based on session IDs.
- The application is intended for local, single-user demonstration.
- Authentication and production-level access controls are not implemented.

## 18. Future Improvements

Potential improvements include:

- Real-time web search API integration.
- PDF and document upload functionality.
- Retrieval-Augmented Generation (RAG).
- Semantic search using embeddings.
- Vector database integration.
- Improved evidence relevance assessment.
- Source reliability evaluation.
- Claim-level citation generation.
- Research report generation.
- User authentication.
- Persistent session navigation.
- Cloud deployment.
- Research performance monitoring.

## 19. Assessment Requirements

| Requirement | Implementation |
|-------------|----------------|
| Research topic input | Terminal and Streamlit interfaces |
| Minimum two tools | Simulated web search and document retrieval |
| Multi-turn conversation | LangGraph MessagesState |
| Source attribution | Retrieved source references |
| Minimum three nodes | Four distinct LangGraph nodes |
| Conditional edges | Planner and Evaluator routing |
| Proper state management | ResearchState |
| Python implementation | Python 3.13 |
| Tool calling | LangChain tools and tool registry |
| State persistence | SQLite checkpointer |
| Graceful error handling | Tool recovery and application validation |
| Setup instructions | README.md |
| Architecture diagram | Mermaid workflow diagram |
| Automated testing | Pytest test suite |


## Application Screenshots

### 1. Application Dashboard

![ResearchMate AI Dashboard](docs/screenshots/dashboard.png)

### 2. LangGraph Research Workflow

![Research Workflow](docs/screenshots/research_workflow.png)

### 3. Multi-Turn Conversation

![Conversation Memory](docs/screenshots/conversation_memory.png)

### 4. Persistent SQLite Memory

![Persistent Memory](docs/screenshots/persistent_memory.png)

### 5. Research Sources and Evidence

![Source References](docs/screenshots/source_references.png)

### 6. Graceful Error Handling

![Error Handling](docs/screenshots/error_handling.png)

### 7. Insufficient Evidence Handling

![Insufficient Evidence](docs/screenshots/insufficient_evidence.png)

### 8. Automated Testing Results

![Testing Results](docs/screenshots/testing_results.png)


## 20. Author

**Zarul Fadzrul Ridzwan**

Bachelor of Software Engineering

Universiti Tenaga Nasional (UNITEN)

Developed as part of a Software Engineering Internship technical assessment.

## 21. Acknowledgements

- LangGraph
- LangChain
- OpenAI
- Streamlit
- SQLite
- Pytest

---

ResearchMate AI — Structured Research, Intelligent Decisions, Persistent Conversations.
