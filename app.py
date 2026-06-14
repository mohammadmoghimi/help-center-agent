import streamlit as st

from vectorstore import (
    build_vectorstore
)

from agent import (
    SupportAgent
)

st.set_page_config(
    page_title="Support Agent"
)

st.title(
    "📞 AI Support Agent"
)

if "agent" not in st.session_state:

    with st.spinner(
        "Building knowledge base..."
    ):

        vectorstore = (
            build_vectorstore()
        )

        st.session_state.agent = (
            SupportAgent(
                vectorstore
            )
        )

if "history" not in st.session_state:

    st.session_state.history = []

question = st.chat_input(
    "Ask something..."
)

if question:

    response = (
        st.session_state.agent.run(
            question
        )
    )

    st.session_state.history.append(
        ("user", question)
    )

    st.session_state.history.append(
        (
            "assistant",
            f"""
Selected API:
{response['selected_api']}

Result:
{response['result']}
"""
        )
    )

for role, msg in (
    st.session_state.history
):

    with st.chat_message(role):

        st.write(msg)