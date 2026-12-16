
from types import SimpleNamespace

from langchain_core.messages import (
    HumanMessage,
    AIMessage
)

from agent.graph import create_agent

from agent.nodes import (
    route_after_planning,
    route_after_evaluation
)

from config import MAX_RESEARCH_RETRIES


# ==========================================
# MOCK AI MODEL
# ==========================================

class FakeLLM:
    """Mock AI model to avoid OpenAI API charges."""

    def with_structured_output(self, schema):
        return SimpleNamespace(
            invoke=lambda messages: schema(
                topic="AI healthcare",
                needs_research=True,
                research_plan=["AI healthcare"]
            )
        )

    def invoke(self, messages):
        return AIMessage(
            content="AI supports medical diagnosis."
        )


# ==========================================
# TEST 1: RESEARCH ROUTE
# ==========================================

def test_research_route():
    assert route_after_planning({
        "needs_research": True
    }) == "research"


# ==========================================
# TEST 2: DIRECT RESPONSE ROUTE
# ==========================================

def test_direct_response_route():
    assert route_after_planning({
        "needs_research": False
    }) == "respond"


# ==========================================
# TEST 3: SUFFICIENT EVIDENCE
# ==========================================

def test_evaluator_sufficient():
    assert route_after_evaluation({
        "sufficient_information": True
    }) == "respond"


# ==========================================
# TEST 4: RESEARCH RETRY
# ==========================================

def test_evaluator_retry():
    assert route_after_evaluation({
        "sufficient_information": False,
        "retry_count": 0
    }) == "retry"


# ==========================================
# TEST 5: MAXIMUM RETRY LIMIT
# ==========================================

def test_evaluator_retry_limit():
    assert route_after_evaluation({
        "sufficient_information": False,
        "retry_count": MAX_RESEARCH_RETRIES + 1
    }) == "respond"


# ==========================================
# TEST 6: AGENT CREATION
# ==========================================

def test_agent_creation():
    agent = create_agent()
    assert agent is not None


# ==========================================
# TEST 7: COMPLETE WORKFLOW
# ==========================================

def test_complete_workflow(monkeypatch):
    """Test the graph without OpenAI API calls."""

    monkeypatch.setattr(
        "agent.nodes.get_llm",
        lambda: FakeLLM()
    )

    agent = create_agent()

    config = {
        "configurable": {
            "thread_id": "test-workflow"
        }
    }

    result = agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content="Explain AI in healthcare"
                )
            ]
        },
        config=config
    )

    assert result["final_answer"]
    assert result["sources"]
    assert "web_search" in result["tools_used"]
    assert "document_search" in result["tools_used"]


# ==========================================
# TEST 8: MULTI-TURN MEMORY
# ==========================================

def test_multi_turn_memory(monkeypatch):
    """Verify conversation history across turns."""

    monkeypatch.setattr(
        "agent.nodes.get_llm",
        lambda: FakeLLM()
    )

    agent = create_agent()

    config = {
        "configurable": {
            "thread_id": "test-memory"
        }
    }

    agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content="Explain AI healthcare"
                )
            ]
        },
        config=config
    )

    result = agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content="What are its benefits?"
                )
            ]
        },
        config=config
    )

    assert len(result["messages"]) == 4

    assert result["messages"][0].content == (
        "Explain AI healthcare"
    )


# ==========================================
# TEST 9: TOOL FAILURE RECOVERY
# ==========================================

def test_graph_tool_failure(monkeypatch):
    """Verify graph continues if web search fails."""

    from tools import execute_tool

    monkeypatch.setattr(
        "agent.nodes.get_llm",
        lambda: FakeLLM()
    )

    def failing_web_search(tool_name, query):

        if tool_name == "web_search":
            return {
                "success": False,
                "results": [],
                "error": "Simulated web search failure"
            }

        return execute_tool(tool_name, query)

    monkeypatch.setattr(
        "agent.nodes.execute_tool",
        failing_web_search
    )

    agent = create_agent()

    result = agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content="Explain AI healthcare"
                )
            ]
        },
        config={
            "configurable": {
                "thread_id": "test-fallback"
            }
        }
    )

    assert result["final_answer"]
    assert result["errors"]
    assert result["sources"]

    assert "document_search" in result["tools_used"]

    assert "Simulated web search failure" in (
        result["errors"]
    )

    assert any(
        item["tool"] == "document_search"
        for item in result["research_results"]
    )


# ==========================================
# TEST 10: INSUFFICIENT EVIDENCE
# ==========================================

def test_insufficient_evidence(monkeypatch):
    """Verify missing evidence produces a safe response."""

    monkeypatch.setattr(
        "agent.nodes.get_llm",
        lambda: FakeLLM()
    )

    monkeypatch.setattr(
        "agent.nodes.execute_tool",
        lambda tool_name, query: {
            "success": True,
            "results": [],
            "error": None
        }
    )

    agent = create_agent()

    result = agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content="Unknown research topic"
                )
            ]
        },
        config={
            "configurable": {
                "thread_id": "test-no-evidence"
            },
            "recursion_limit": 30
        }
    )

    assert result["research_results"] == []
    assert result["sources"] == []

    assert "sufficient information" in (
        result["final_answer"]
    )

    assert result["retry_count"] == (
        MAX_RESEARCH_RETRIES + 1
    )
