import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

# -------------------------
# Page config
# -------------------------
st.set_page_config(
    page_title="Azure SQL Chatbot",
    page_icon="🗄️",
    layout="centered"
)

st.title("Azure SQL Chatbot")
st.caption("Ask questions about your data in plain English.")

# -------------------------
# Session state
# -------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------
# Render chat history
# -------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

        if msg["role"] == "assistant" and msg.get("query_type"):
            st.badge(msg["query_type"])

        if msg["role"] == "assistant" and msg.get("sql"):
            with st.expander("Show SQL"):
                st.code(msg["sql"], language="sql")

        if msg["role"] == "assistant" and msg.get("rows"):
            with st.expander("Show raw results"):
                st.json(msg["rows"])

# -------------------------
# Chat input
# -------------------------
question = st.chat_input("Ask a question about your data...")

if question:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    # Call FastAPI
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = requests.post(
                    f"{API_URL}/query",
                    json={"question": question},
                    timeout=30
                )
                data = response.json()

                if response.status_code == 200:
                    answer = data.get("answer", "No answer returned.")
                    query_type = data.get("query_type")
                    sql = data.get("sql")
                    rows = data.get("rows")

                    st.markdown(answer)

                    if query_type:
                        st.badge(query_type)

                    if sql:
                        with st.expander("Show SQL"):
                            st.code(sql, language="sql")

                    if rows:
                        with st.expander("Show raw results"):
                            st.json(rows)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "query_type": query_type,
                        "sql": sql,
                        "rows": rows
                    })

                else:
                    error = data.get("detail", "Something went wrong.")
                    st.error(error)
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error
                    })

            except requests.exceptions.ConnectionError:
                msg = "Cannot connect to API. Make sure FastAPI is running on port 8000."
                st.error(msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": msg
                })

            except Exception as e:
                msg = f"Unexpected error: {str(e)}"
                st.error(msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": msg
                })