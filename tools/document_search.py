
from pathlib import Path
from langchain_core.tools import tool
from tools.retrieval import search_dataset


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR / "data" / "research_documents.json"
)


@tool
def document_search(query: str) -> list[dict]:
    """Retrieve relevant information from local research documents.

    Returns matching research notes with source references.
    """

    return search_dataset(
        file_path=DATA_PATH,
        query=query,
        tool_name="document_search",
        limit=3
    )
