from services.query_classifier import classify_question
from sql.templates import ROW_COUNT_SQL
from sql.validator import validate_sql
from sql.executor import execute_sql
from services.answer_generator import generate_answer
from llm.openai_client import get_openai_client
from core.prompts import SYSTEM_PROMPT
from core.config import AZURE_OPENAI_DEPLOYMENT


def _generate_sql(question: str) -> str:
    """Call Azure OpenAI to generate SQL from a natural language question."""
    client = get_openai_client()
    response = client.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question}
        ],
        temperature=0,
    )
    return response.choices[0].message.content.strip()


def run_text_to_sql_pipeline(question: str) -> dict:

    try:
        query_type = classify_question(question)

        # -------------------------
        # UNANSWERABLE
        # -------------------------
        if query_type == "UNANSWERABLE":
            return {
                "question": question,
                "query_type": query_type,
                "answer": "This question cannot be answered using the available database."
            }

        # -------------------------
        # METADATA (no LLM SQL)
        # -------------------------
        if query_type == "METADATA":
            sql = ROW_COUNT_SQL
            columns, rows = execute_sql(sql)
            answer = generate_answer(question, columns, rows)
            return {
                "question": question,
                "query_type": query_type,
                "sql": sql,
                "answer": answer,
                "rows": rows
            }

        # -------------------------
        # AGGREGATION / ROW_LEVEL
        # -------------------------
        raw_sql = _generate_sql(question)

        # Handle UNANSWERABLE signal from LLM
        if raw_sql.strip().upper() == "UNANSWERABLE":
            return {
                "question": question,
                "query_type": query_type,
                "answer": "This question cannot be answered using the available database schema."
            }

        sql = validate_sql(raw_sql)
        columns, rows = execute_sql(sql)
        answer = generate_answer(question, columns, rows)

        return {
            "question": question,
            "query_type": query_type,
            "sql": sql,
            "answer": answer,
            "rows": rows
        }

    except Exception as e:
        return {
            "question": question,
            "answer": f"Pipeline error: {str(e)}"
        }