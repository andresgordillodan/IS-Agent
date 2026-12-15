import streamlit as st

from src.llm import generate_response
from src.config import OLLAMA_MODEL


st.set_page_config(
    page_title="IS-Agent",
    page_icon="💻",
    layout="wide"
)

st.title("IS-Agent")
st.caption("AI-Powered Information Systems Assistant")


# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar
with st.sidebar:

    st.header("Workspace")

    st.subheader("Active Model")
    st.code(OLLAMA_MODEL)

    st.divider()

    st.subheader("Modules")

    st.write("✅ AI Assistant")
    st.write("⏳ SQL Assistant")
    st.write("⏳ Data Analytics")
    st.write("⏳ Business Intelligence")
    st.write("⏳ Document Retrieval")
    st.write("⏳ Data Quality")

    st.divider()

    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.rerun()


# Display conversation history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Accept user input
if prompt := st.chat_input("Ask about Information Systems..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Processing request..."):

            try:

                response = generate_response(
                    st.session_state.messages
                )

                st.markdown(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as error:

                st.error(f"LLM connection failed: {error}")