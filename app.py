
import streamlit as st

from uuid import uuid4
from langchain_core.messages import HumanMessage

from agent.memory import create_persistent_agent
from config import OPENAI_MODEL


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ResearchMate AI",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM STYLING
# ==========================================

st.markdown(
    """
    <style>
    .block-container {
        max-width: 1100px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    [data-testid="stChatMessage"] {
        border: 1px solid #334155;
        border-radius: 14px;
        padding: 16px;
        margin-bottom: 12px;
    }

    [data-testid="stMetric"] {
        background-color: #1E293B;
        padding: 16px;
        border-radius: 12px;
        border: 1px solid #334155;
    }

    [data-testid="stSidebar"] {
        border-right: 1px solid #334155;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# SESSION MANAGEMENT
# ==========================================

if "thread_id" not in st.session_state:
    st.session_state.thread_id = "default"

if "session_ids" not in st.session_state:
    st.session_state.session_ids = [
        st.session_state.thread_id
    ]


def get_config():
    """Return LangGraph conversation configuration."""

    return {
        "configurable": {
            "thread_id": st.session_state.thread_id
        },
        "recursion_limit": 30
    }


def start_new_chat():
    """Create an independent research session."""

    new_id = str(uuid4())

    st.session_state.thread_id = new_id
    st.session_state.session_ids.append(new_id)


def load_session(session_id):
    """Switch to an existing research session."""

    session_id = session_id.strip()

    if session_id:

        st.session_state.thread_id = session_id

        if session_id not in st.session_state.session_ids:
            st.session_state.session_ids.append(session_id)

        return True

    return False


def read_conversation():
    """Retrieve persisted conversation state."""

    with create_persistent_agent() as agent:

        snapshot = agent.get_state(
            get_config()
        )

        return dict(snapshot.values or {})


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("ResearchMate AI")

    st.caption(
        "Intelligent Research Assistant"
    )

    st.divider()

    if st.button(
        "＋ New conversation",
        use_container_width=True,
        type="primary"
    ):
        start_new_chat()
        st.rerun()

    st.subheader("Research Sessions")

    for session_id in st.session_state.session_ids:

        is_active = (
            session_id ==
            st.session_state.thread_id
        )

        label = (
            "Default conversation"
            if session_id == "default"
            else f"Session {session_id[:8]}"
        )

        if st.button(
            label,
            key=f"session_{session_id}",
            use_container_width=True,
            type="primary" if is_active else "secondary"
        ):

            load_session(session_id)
            st.rerun()

    st.divider()

    st.subheader("Restore Conversation")

    restore_id = st.text_input(
        "Enter session ID",
        placeholder="Paste your previous session ID"
    )

    if st.button(
        "Restore session",
        use_container_width=True
    ):

        if load_session(restore_id):
            st.rerun()

        else:
            st.warning("Enter a valid session ID.")

    st.caption("Current session ID")

    st.code(
        st.session_state.thread_id,
        language=None
    )

    st.divider()

    st.subheader("System Configuration")

    st.write("Agent: LangGraph")
    st.write(f"Model: {OPENAI_MODEL}")
    st.write("Memory: SQLite")
    st.write("Interface: Streamlit")

    st.divider()

    st.info(
        "Research uses a simulated web dataset "
        "and local research documents."
    )


# ==========================================
# MAIN PAGE HEADER
# ==========================================

st.title("🔎 ResearchMate AI")

st.caption(
    "Plan, research, evaluate and explore "
    "information with an intelligent AI agent."
)

st.divider()


# ==========================================
# LOAD PERSISTENT CHAT HISTORY
# ==========================================

try:

    state = read_conversation()

except Exception as error:

    st.error(
        "Unable to load conversation history."
    )

    st.caption(
        f"Error type: {type(error).__name__}"
    )

    st.stop()


messages = state.get("messages", [])


# ==========================================
# WELCOME SCREEN
# ==========================================

if not messages:

    st.subheader("Start your research")

    st.write(
        "Ask a question and ResearchMate AI "
        "will collect information from its "
        "available research sources."
    )

    st.markdown(
        """
        **Suggested research topics**

        - Artificial intelligence in healthcare
        - Renewable energy
        - Cybersecurity
        - Machine learning
        """
    )

    st.caption(
        "The current research dataset is limited "
        "to prepared demonstration topics."
    )


# ==========================================
# DISPLAY CONVERSATION HISTORY
# ==========================================

for message in messages:

    if message.type == "human":

        with st.chat_message("user"):
            st.markdown(str(message.content))

    elif message.type == "ai":

        with st.chat_message("assistant"):
            st.markdown(str(message.content))


# ==========================================
# RESEARCH WORKFLOW EXECUTION
# ==========================================

def execute_research(question):
    """Run the agent and display actual node updates."""

    config = get_config()

    with st.status(
        "Research in progress...",
        expanded=True
    ) as status:

        try:

            with create_persistent_agent() as agent:

                previous_tool_count = 0
                previous_error_count = 0

                for update in agent.stream(
                    {
                        "messages": [
                            HumanMessage(content=question)
                        ]
                    },
                    config=config,
                    stream_mode="updates",
                    version="v1"
                ):

                    for node_name, node_output in update.items():

                        if not isinstance(node_output, dict):
                            continue

                        if node_name == "planner":

                            st.write(
                                "✅ Planner: "
                                "Research plan generated"
                            )

                            topic = node_output.get("topic")

                            if topic:
                                st.caption(
                                    f"Topic: {topic}"
                                )

                            for query in node_output.get(
                                "research_plan", []
                            ):
                                st.caption(
                                    f"Search query: {query}"
                                )

                            if not node_output.get(
                                "needs_research", True
                            ):
                                st.write(
                                    "Using existing "
                                    "conversation context."
                                )

                        elif node_name == "researcher":

                            st.write(
                                "✅ Researcher: "
                                "Research attempt completed"
                            )

                            tools = node_output.get(
                                "tools_used", []
                            )

                            for name in tools[
                                previous_tool_count:
                            ]:
                                st.write(
                                    f"🔧 Tool attempted: {name}"
                                )

                            previous_tool_count = len(tools)

                            errors = node_output.get(
                                "errors", []
                            )

                            for error in errors[
                                previous_error_count:
                            ]:
                                st.warning(error)

                            previous_error_count = len(errors)

                        elif node_name == "evaluator":

                            sufficient = node_output.get(
                                "sufficient_information",
                                False
                            )

                            if sufficient:

                                st.write(
                                    "✅ Evaluator: Minimum "
                                    "evidence requirement met"
                                )

                            else:

                                st.write(
                                    "⚠️ Evaluator: "
                                    "Limited evidence"
                                )

                        elif node_name == "responder":

                            st.write(
                                "✅ Responder: "
                                "Answer generated"
                            )

                snapshot = agent.get_state(config)

                result = dict(
                    snapshot.values or {}
                )

            status.update(
                label="Research completed",
                state="complete",
                expanded=False
            )

            return result

        except Exception as error:

            status.update(
                label="Research unsuccessful",
                state="error",
                expanded=True
            )

            st.error(
                "The agent could not complete "
                "your request."
            )

            st.caption(
                f"Error type: {type(error).__name__}"
            )

            st.info(
                "Check your API configuration, "
                "internet connection or API balance."
            )

            return None


# ==========================================
# USER CHAT INPUT
# ==========================================

question = st.chat_input(
    "Ask a research question..."
)

if question:

    question = question.strip()

    if not question:

        st.warning(
            "Please enter a research question."
        )

    else:

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            result = execute_research(question)

            if result is not None:

                answer = result.get(
                    "final_answer",
                    "No answer was generated."
                )

                st.markdown(answer)

                state = result


# ==========================================
# RESEARCH INFORMATION PANEL
# ==========================================

if state.get("messages"):

    st.divider()

    st.subheader("Research Activity")

    tools_used = state.get("tools_used", [])

    research_results = state.get(
        "research_results", []
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Unique tools used",
            len(set(tools_used))
        )

    with col2:

        st.metric(
            "Retrieved findings",
            len(research_results)
        )

    with col3:

        st.metric(
            "Research attempts",
            state.get("retry_count", 0)
        )

    with st.expander("Research plan"):

        st.write(
            "Topic:",
            state.get("topic", "Not available")
        )

        for query in state.get("research_plan", []):
            st.write(f"- {query}")

    with st.expander("Tools executed"):

        if tools_used:

            for index, name in enumerate(
                tools_used, start=1
            ):
                st.write(f"{index}. {name}")

        else:

            st.caption(
                "No additional research tools "
                "were needed for this turn."
            )

    with st.expander("Research sources"):

        sources = state.get("sources", [])

        if sources:

            for index, source in enumerate(
                sources, start=1
            ):
                st.write(f"{index}. {source}")

        else:
            st.caption("No sources available.")

    with st.expander("Retrieved evidence"):

        for finding in research_results:

            st.markdown(
                f"**{finding['title']}**"
            )

            st.write(finding["content"])

            st.caption(
                f"Source: {finding['source']}"
            )

            st.caption(
                f"Tool: {finding['tool']}"
            )

            st.divider()

    errors = state.get("errors", [])

    if errors:

        with st.expander("Research warnings"):

            for error in errors:
                st.warning(error)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "ResearchMate AI | LangGraph · OpenAI · "
    "SQLite · Streamlit"
)
