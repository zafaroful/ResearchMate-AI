
import importlib
from tools import execute_tool


def test_web_search():
    """Verify simulated web search."""

    response = execute_tool(
        "web_search", "AI healthcare"
    )

    assert response["success"] is True
    assert len(response["results"]) > 0
    assert response["results"][0]["source"]
    assert response["results"][0]["tool"] == "web_search"


def test_document_search():
    """Verify local document retrieval."""

    response = execute_tool(
        "document_search", "AI healthcare"
    )

    assert response["success"] is True
    assert len(response["results"]) > 0
    assert response["results"][0]["source"]
    assert response["results"][0]["tool"] == "document_search"


def test_invalid_tool():
    """Verify unknown tool error handling."""

    response = execute_tool(
        "invalid_tool", "AI healthcare"
    )

    assert response["success"] is False
    assert response["error"] is not None


def test_empty_query():
    """Verify empty query validation."""

    response = execute_tool("web_search", "")

    assert response["success"] is False
    assert response["results"] == []


def test_no_results():
    """Verify handling of an unmatched query."""

    response = execute_tool(
        "web_search", "zzzzunknown"
    )

    assert response["success"] is True
    assert response["results"] == []


def test_missing_dataset(monkeypatch, tmp_path):
    """Verify graceful handling of a missing file."""

    module = importlib.import_module(
        "tools.web_search"
    )

    monkeypatch.setattr(
        module,
        "DATA_PATH",
        tmp_path / "missing.json"
    )

    response = execute_tool(
        "web_search", "AI healthcare"
    )

    assert response["success"] is False
    assert response["results"] == []
    assert response["error"] is not None


def test_fallback_document_search():
    """Verify that another tool can still operate."""

    failed = execute_tool(
        "invalid_tool", "AI healthcare"
    )

    fallback = execute_tool(
        "document_search", "AI healthcare"
    )

    assert failed["success"] is False
    assert fallback["success"] is True
    assert len(fallback["results"]) > 0
