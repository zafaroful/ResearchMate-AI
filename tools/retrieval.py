
import json
import re
from pathlib import Path


STOP_WORDS = {
    "what", "is", "are", "the", "of", "in",
    "a", "an", "and", "to", "for", "it",
    "its", "explain", "about", "me", "tell",
    "how", "does", "can", "with"
}


def tokenize(text: str) -> set[str]:
    """Convert text into searchable keywords."""

    words = set(re.findall(r"\b\w+\b", text.lower()))
    return words - STOP_WORDS


def search_dataset(
    file_path: Path,
    query: str,
    tool_name: str,
    limit: int = 3
) -> list[dict]:
    """Search a JSON dataset using keyword matching."""

    if not query.strip():
        return []

    query_words = tokenize(query)

    with file_path.open("r", encoding="utf-8-sig") as file:
        documents = json.load(file)

    ranked_results = []

    for document in documents:

        searchable_text = (
            document["title"] + " "
            + document["content"] + " "
            + " ".join(document.get("keywords", []))
        )

        document_words = tokenize(searchable_text)

        score = len(query_words & document_words)

        if score > 0:
            result = {
                "title": document["title"],
                "content": document["content"],
                "source": document["source"],
                "tool": tool_name
            }

            ranked_results.append((score, result))

    ranked_results.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return [
        result
        for score, result in ranked_results[:limit]
    ]
