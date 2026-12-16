# ResearchMate AI – Software Testing Report

**Author:** Zarul Fadzrul Ridzwan | UNITEN
**Date:** 16 December 2026

## Environment and scope
Windows, Python 3.13.3, pytest 9.2.0, LangGraph, Streamlit and SQLite. Mocked AI responses and temporary databases are used where applicable.

## Automated results
The developer reported successful Phase 7 testing. The planned suite contains 28 tests; final full-suite output has not been independently verified. Earlier screenshots showed 18 passing tests and a separate three-test SQLite pass.

| Module | Count | Coverage |
|---|---:|---|
| test_state.py | 3 | Initial state, message merging, independent state |
| test_tools.py | 7 | Both tools, invalid/empty input, no matches, missing dataset, fallback availability |
| test_agent.py | 10 | Routing, retry limits, graph creation, workflow, memory, tool failure, no evidence |
| test_memory.py | 3 | Database creation, reopening, session isolation |
| test_app.py | 5 | App loading, input, default/new session, restore ID |
| Total | 28 | Reported successful; final log to attach |

Run: `python -m pytest tests/ -v --tb=short`

## Manual testing
| ID | Scenario | Expected behaviour | Evidence |
|---|---|---|---|
| M01 | Ask AI healthcare question | Answer and source URLs displayed | Observed |
| M02 | Ask a follow-up question | Retains topic and context | To record |
| M03 | Request a summary | Skips research when appropriate | To record |
| M04 | Restart; restore session ID | Previous chat restored | To record |
| M05 | Create new conversation | Independent chat history | To record |
| M06 | Rename web_sources.json temporarily | Document retrieval continues; warning shown | To record |
| M07 | Rename research_documents.json temporarily | Simulated web search continues | To record |
| M08 | Ask unsupported topic | No evidence message; bounded retries | To record |
| M09 | Temporarily rename both datasets | Graceful failure; UI stays usable | To record |
| M10 | Use temporary invalid API key | Friendly API error; UI stays usable | To record |
| M11 | Submit blank input | No research request executed | To record |

## Defects and fixes
- AppTest file path error: use an absolute path derived from pathlib.
- Missing pytest: activate .venv.
- Missing agent tests: restore the original eight and append the two Phase 6 tests.

## Limitations and conclusion
Mocked tests do not prove live model accuracy. Simulated web search, limited datasets and heuristic evidence evaluation constrain research quality. Session IDs are not authentication. The application is a local demonstration. Attach the final pytest log and document individual manual test outcomes before submission. Restore datasets and API configuration after testing. No independent local execution was performed for this report.
