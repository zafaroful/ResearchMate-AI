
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


def test_research_route():
    assert route_after_planning({
        "needs_research": True
    }) == "research"


def test_direct_response_route():
    assert route_after_planning({
        "needs_research": False
    }) == "respond"


def test_evaluator_sufficient():
    assert route_after_evaluation({
        "sufficient_information": True
    }) == "respond"


def test_evaluator_retry():
    assert route_after_evaluation({
        "sufficient_information": False,
        "retry_count": 0
    }) == "retry"


def test_evaluator_retry_limit():
    assert route_after_evaluation({
        "sufficient_information": False,
        "retry_count": MAX_RESEARCH_RETRIES + 1
    }) == "respond"


def test_agent_creation():
    agent = create_agent()
    assert agent is not None


class FakeLLM:
    """Mock AI model to avoid API charges."""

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


def test_complete_workflow(monkeypatch):
    """Test the complete graph without OpenAI calls."""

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
        {"messages": [
            HumanMessage(content="Explain AI healthcare")
        ]},
        config=config
    )

    result = agent.invoke(
        {"messages": [
            HumanMessage(content="What are its benefits?")
        ]},
        config=config
    )

    assert len(result["messages"]) == 4

    assert result["messages"][0].content == (
        "Explain AI healthcare"
    )
