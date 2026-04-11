import streamlit as st
from services.text_to_sql import run_text_to_sql_pipeline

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
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = run_text_to_sql_pipeline(question)

                answer = result.get("answer", "No answer returned.")
                query_type = result.get("query_type")
                sql = result.get("sql")
                rows = result.get("rows")

                st.markdown(answer)

                if query_type:
                    st.badge(query_type)

                if sql:
                    with st.expander("Show SQL"):
                        st.code(sql, language="sql")

                if rows:
                    with st.expander("Show raw results"):
                        st.json([list(row) for row in rows])

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "query_type": query_type,
                    "sql": sql,
                    "rows": [list(row) for row in rows] if rows else None
                })

            except Exception as e:
                msg = f"Error: {str(e)}"
                st.error(msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": msg
                })