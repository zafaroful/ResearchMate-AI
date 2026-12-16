
import json

from tools.web_search import web_search
from tools.document_search import document_search


# Register all available research tools.
AVAILABLE_TOOLS = [
    web_search,
    document_search
]

# Map tool names to callable tools.
TOOL_REGISTRY = {
    research_tool.name: research_tool
    for research_tool in AVAILABLE_TOOLS
}


def execute_tool(
    tool_name: str,
    query: str
) -> dict:
    """Execute a research tool safely."""

    if tool_name not in TOOL_REGISTRY:
        return {
            "success": False,
            "results": [],
            "error": f"Unknown tool: {tool_name}"
        }

    if not query.strip():
        return {
            "success": False,
            "results": [],
            "error": "Research query cannot be empty."
        }

    try:
        results = TOOL_REGISTRY[tool_name].invoke(
            {"query": query}
        )

        return {
            "success": True,
            "results": results,
            "error": None
        }

    except (
        OSError,
        ValueError,
        TypeError,
        KeyError
    ) as error:

        return {
            "success": False,
            "results": [],
            "error": (
                f"{tool_name} failed: "
                f"{type(error).__name__}"
            )
        }
