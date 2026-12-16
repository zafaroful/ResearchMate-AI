
from pathlib import Path
from langchain_core.tools import tool
from tools.retrieval import search_dataset


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "web_sources.json"


@tool
def web_search(query: str) -> list[dict]:
    """Search a simulated web dataset for research information.

    Returns relevant findings with reference URLs.
    This tool does not perform live internet searches.
    """

    return search_dataset(
        file_path=DATA_PATH,
        query=query,
        tool_name="web_search",
        limit=3
    )
