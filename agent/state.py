from typing_extensions import TypedDict

from langgraph.graph import MessagesState


class ResearchSource(TypedDict):
    """Structure of a research source."""

    title: str
    content: str
    source: str
    tool: str


class ResearchTurn(TypedDict):
    """Fields reset for each new research request."""

    # Research topic and planning
    topic: str
    research_plan: list[str]

    # Research findings
    research_results: list[ResearchSource]
    sources: list[str]

    # Agent decisions
    needs_research: bool
    sufficient_information: bool

    # Error handling
    retry_count: int
    errors: list[str]

    # Execution history
    tools_used: list[str]

    # Generated response
    final_answer: str


class ResearchState(MessagesState, ResearchTurn):
    """Conversation history managed by LangGraph plus the current research turn."""


def initialize_research_state() -> ResearchTurn:
    """Return fresh per-turn fields, leaving the messages channel untouched."""

    return {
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
