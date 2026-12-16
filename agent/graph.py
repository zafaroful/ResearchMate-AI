
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from agent.state import ResearchState

from agent.nodes import (
    planner_node,
    researcher_node,
    evaluator_node,
    responder_node,
    route_after_planning,
    route_after_evaluation
)


def build_graph():
    """Construct the research assistant workflow."""

    workflow = StateGraph(ResearchState)

    # Register nodes.
    workflow.add_node("planner", planner_node)
    workflow.add_node("researcher", researcher_node)
    workflow.add_node("evaluator", evaluator_node)
    workflow.add_node("responder", responder_node)

    # Entry point.
    workflow.add_edge(START, "planner")

    # Decide whether research is necessary.
    workflow.add_conditional_edges(
        "planner",
        route_after_planning,
        {
            "research": "researcher",
            "respond": "responder"
        }
    )

    # Evaluate collected research.
    workflow.add_edge(
        "researcher",
        "evaluator"
    )

    # Retry research or generate an answer.
    workflow.add_conditional_edges(
        "evaluator",
        route_after_evaluation,
        {
            "retry": "researcher",
            "respond": "responder"
        }
    )

    # End the workflow.
    workflow.add_edge("responder", END)

    return workflow


def create_agent(checkpointer=None):
    """Compile the LangGraph research agent."""

    if checkpointer is None:
        checkpointer = InMemorySaver()

    workflow = build_graph()

    return workflow.compile(
        checkpointer=checkpointer
    )
