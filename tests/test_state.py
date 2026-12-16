from langchain_core.messages import AIMessage, HumanMessage
from langgraph.graph import START, StateGraph

from agent.state import ResearchState, initialize_research_state


def test_initial_state():
    """A turn reset supplies every research default and omits conversation history."""
    assert initialize_research_state() == {
        "topic": "",
        "research_plan": [],
        "research_results": [],
        "sources": [],
        "needs_research": True,
        "sufficient_information": False,
        "retry_count": 0,
        "errors": [],
        "tools_used": [],
        "final_answer": "",
    }


def test_conversation_history():
    """Exercise the message reducer inherited by the actual graph schema."""
    history = [
        HumanMessage(content="Explain AI in healthcare"),
        AIMessage(content="AI can support medical diagnosis."),
    ]
    follow_up = HumanMessage(content="What are its disadvantages?")

    def next_turn(state: ResearchState):
        return {**initialize_research_state(), "messages": [follow_up]}

    graph = StateGraph(ResearchState)
    graph.add_node("next_turn", next_turn)
    graph.add_edge(START, "next_turn")
    result = graph.compile().invoke(
        {**initialize_research_state(), "messages": history, "retry_count": 1}
    )

    assert result["messages"] == [*history, follow_up]
    assert result["retry_count"] == 0


def test_independent_research_states():
    """Each turn owns all of its mutable lists."""
    first = initialize_research_state()
    second = initialize_research_state()

    for field, value in first.items():
        if isinstance(value, list):
            assert value is not second[field], field
