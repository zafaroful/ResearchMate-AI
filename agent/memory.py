
from contextlib import contextmanager
from pathlib import Path

from langgraph.checkpoint.sqlite import SqliteSaver

from config import DATABASE_PATH
from agent.graph import create_agent


@contextmanager
def create_persistent_agent(database_path=None):
    """Create an agent with persistent SQLite memory."""

    db_path = Path(database_path or DATABASE_PATH)

    # Ensure the database directory exists.
    db_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Keep the database connection open while
    # the agent is being used.
    with SqliteSaver.from_conn_string(
        str(db_path)
    ) as checkpointer:

        agent = create_agent(
            checkpointer=checkpointer
        )

        yield agent
