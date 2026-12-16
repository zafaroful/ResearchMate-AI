
from pathlib import Path
from streamlit.testing.v1 import AppTest


# Locate the main project directory.
BASE_DIR = Path(__file__).resolve().parent.parent

# Absolute path to the Streamlit application.
APP_PATH = BASE_DIR / "app.py"


def configure_test_database(monkeypatch, tmp_path):
    """Use an isolated database for frontend tests."""

    monkeypatch.setattr(
        "agent.memory.DATABASE_PATH",
        tmp_path / "frontend_test.db"
    )


# ==========================================
# TEST 1: APPLICATION LOADING
# ==========================================

def test_app_loads(monkeypatch, tmp_path):
    """Verify the Streamlit application loads."""

    configure_test_database(
        monkeypatch, tmp_path
    )

    app = AppTest.from_file(str(APP_PATH))

    app.run(timeout=30)

    assert len(app.exception) == 0


# ==========================================
# TEST 2: CHAT INPUT
# ==========================================

def test_chat_input_exists(monkeypatch, tmp_path):
    """Verify the research input is available."""

    configure_test_database(
        monkeypatch, tmp_path
    )

    app = AppTest.from_file(str(APP_PATH))

    app.run(timeout=30)

    assert len(app.exception) == 0
    assert len(app.chat_input) == 1


# ==========================================
# TEST 3: DEFAULT SESSION
# ==========================================

def test_default_session(monkeypatch, tmp_path):
    """Verify the default session is initialized."""

    configure_test_database(
        monkeypatch, tmp_path
    )

    app = AppTest.from_file(str(APP_PATH))

    app.run(timeout=30)

    assert len(app.exception) == 0
    assert app.session_state["thread_id"] == "default"


# ==========================================
# TEST 4: NEW CONVERSATION
# ==========================================

def test_new_conversation(monkeypatch, tmp_path):
    """Verify a new session receives a different ID."""

    configure_test_database(
        monkeypatch, tmp_path
    )

    app = AppTest.from_file(str(APP_PATH))

    app.run(timeout=30)

    original_id = app.session_state["thread_id"]

    button = next(
        button
        for button in app.button
        if "New conversation" in button.label
    )

    button.click().run(timeout=30)

    assert len(app.exception) == 0

    assert (
        app.session_state["thread_id"]
        != original_id
    )


# ==========================================
# TEST 5: RESTORE CONVERSATION
# ==========================================

def test_restore_conversation(monkeypatch, tmp_path):
    """Verify switching to a supplied session ID."""

    configure_test_database(
        monkeypatch, tmp_path
    )

    app = AppTest.from_file(str(APP_PATH))

    app.run(timeout=30)

    app.text_input[0].set_value(
        "demo-restored-session"
    )

    button = next(
        button
        for button in app.button
        if button.label == "Restore session"
    )

    button.click().run(timeout=30)

    assert len(app.exception) == 0

    assert (
        app.session_state["thread_id"]
        == "demo-restored-session"
    )
