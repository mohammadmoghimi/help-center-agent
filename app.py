import streamlit as st

from vectorstore import build_vectorstore
from agent import APISelectorAgent


st.title("📞 AI Support Agent (RAG + LLM API Selector)")


if "agent" not in st.session_state:

    with st.spinner("Loading system..."):

        vectorstore = build_vectorstore()

        st.session_state.agent = APISelectorAgent(
            vectorstore
        )


if "chat" not in st.session_state:
    st.session_state.chat = []


question = st.chat_input("Ask a customer request...")


if question:

    response = st.session_state.agent.run(question)

    st.session_state.chat.append(
        ("user", question)
    )

    st.session_state.chat.append(
        (
            "assistant",
            f"""
Selected API: {response['selected_api']}
Result: {response['result']}
"""
        )
    )


for role, msg in st.session_state.chat:

    with st.chat_message(role):

        st.write(msg)