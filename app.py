import streamlit as st
import time

from vectorstore import build_vectorstore
from agent import APISelectorAgent


# -------------------------
# PAGE CONFIG
# -------------------------

st.set_page_config(
    page_title="AI Support Agent",
    page_icon="🤖",
    layout="wide"
)

# -------------------------
# CUSTOM CSS
# -------------------------

st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.big-title {
    text-align:center;
    font-size:40px;
    font-weight:bold;
    color:#00d4ff;
}

.subtitle {
    text-align:center;
    color:gray;
    margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# TITLE
# -------------------------

st.markdown(
    '<div class="big-title">🤖 AI Support Agent</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">LangChain + ChromaDB + Ollama + Flask APIs</div>',
    unsafe_allow_html=True
)

# -------------------------
# SESSION STATE
# -------------------------

if "chat" not in st.session_state:
    st.session_state.chat = []

if "logs" not in st.session_state:
    st.session_state.logs = []

# -------------------------
# LOAD AGENT
# -------------------------

if "agent" not in st.session_state:

    with st.spinner("Loading AI System..."):

        vectorstore = build_vectorstore()

        st.session_state.agent = APISelectorAgent(
            vectorstore
        )

# -------------------------
# SIDEBAR
# -------------------------

with st.sidebar:

    st.header("⚙️ System Monitor")

    st.success("LLM: Gemma2:2B")
    st.success("Vector DB: ChromaDB")
    st.success("Backend: Flask APIs")

    st.metric(
        "Available APIs",
        "15"
    )

    st.divider()

    st.markdown("### 🔄 Request Flow")

    st.markdown("""
User

⬇

ChromaDB

⬇

Gemma2

⬇

API Selection

⬇

Flask API

⬇

Response
""")

    st.divider()

    st.markdown("### 🧠 Agent Activity")

    if st.session_state.logs:

        for log in reversed(
            st.session_state.logs[-10:]
        ):
            st.caption(log)

# -------------------------
# USER INPUT
# -------------------------

question = st.chat_input(
    "Ask a customer request..."
)

if question:

    st.session_state.logs.append(
        f"📨 User Request: {question}"
    )

    with st.spinner(
        "🤖 Thinking..."
    ):

        response = (
            st.session_state.agent.run(
                question
            )
        )

    selected_api = (
        response["selected_api"]
    )

    result = (
        response["result"]
    )

    st.session_state.logs.append(
        f"🔍 Selected API: {selected_api}"
    )

    st.session_state.logs.append(
        f"✅ API Executed"
    )

    st.session_state.chat.append(
        (
            "user",
            question
        )
    )

    st.session_state.chat.append(
        (
            "assistant",
            {
                "api": selected_api,
                "result": result
            }
        )
    )

# -------------------------
# CHAT HISTORY
# -------------------------

for role, msg in st.session_state.chat:

    with st.chat_message(role):

        if role == "user":

            st.write(msg)

        else:

            api_name = msg["api"]
            result = msg["result"]

            if api_name == "NONE":

                st.warning(
                    result
                )

            else:

                st.info(
                    f"🛠 Selected API: {api_name}"
                )

                placeholder = st.empty()

                text = str(result)

                displayed = ""

                for char in text:

                    displayed += char

                    placeholder.markdown(
                        displayed
                    )

                    time.sleep(0.01)

                st.success(
                    "API executed successfully"
                )

# -------------------------
# FOOTER
# -------------------------

st.divider()

st.caption(
    "🚀 AI Telecom Agent | LangChain + Ollama + ChromaDB"
)