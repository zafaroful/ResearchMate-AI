
from types import SimpleNamespace

from langchain_core.messages import (
    HumanMessage,
    AIMessage
)

from agent.memory import create_persistent_agent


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
            content="AI supports healthcare."
        )


# ==========================================
# TEST 1: PERSISTENCE AFTER RESTART
# ==========================================

def test_persistence_after_restart(
    monkeypatch, tmp_path
):
    """Verify conversation survives application restart."""

    monkeypatch.setattr(
        "agent.nodes.get_llm",
        lambda: FakeLLM()
    )

    database = tmp_path / "test_memory.db"

    config = {
        "configurable": {
            "thread_id": "test-session"
        }
    }

    # First application session.
    with create_persistent_agent(database) as agent:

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

    # Reopen the same database.
    with create_persistent_agent(database) as agent:

        snapshot = agent.get_state(config)

        assert len(snapshot.values["messages"]) == 2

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
# TEST 2: SEPARATE CONVERSATION SESSIONS
# ==========================================

def test_separate_sessions(monkeypatch, tmp_path):
    """Verify different sessions remain isolated."""

    monkeypatch.setattr(
        "agent.nodes.get_llm",
        lambda: FakeLLM()
    )

    database = tmp_path / "test_sessions.db"

    config_a = {
        "configurable": {
            "thread_id": "session-a"
        }
    }

    config_b = {
        "configurable": {
            "thread_id": "session-b"
        }
    }

    with create_persistent_agent(database) as agent:

        agent.invoke(
            {
                "messages": [
                    HumanMessage(
                        content="Explain AI healthcare"
                    )
                ]
            },
            config=config_a
        )

        state_a = agent.get_state(config_a)
        state_b = agent.get_state(config_b)

        assert len(
            state_a.values["messages"]
        ) == 2

        assert state_b.values.get(
            "messages", []
        ) == []


# ==========================================
# TEST 3: DATABASE CREATION
# ==========================================

def test_database_creation(monkeypatch, tmp_path):
    """Verify SQLite database is created automatically."""

    monkeypatch.setattr(
        "agent.nodes.get_llm",
        lambda: FakeLLM()
    )

    database = tmp_path / "test_database.db"

    config = {
        "configurable": {
            "thread_id": "test-db"
        }
    }

    with create_persistent_agent(database) as agent:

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

    assert database.exists()
