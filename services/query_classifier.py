from llm.openai_client import get_openai_client
from core.config import AZURE_OPENAI_DEPLOYMENT

def classify_question(question: str) -> str:
    client = get_openai_client()

    prompt = f"""
Classify the user question into EXACTLY ONE category based on USER INTENT,
not based on SQL functions.

Categories:

- METADATA:
  Questions about tables, schema, row counts, number of records,
  database structure, or table-level information.

- AGGREGATION:
  Questions about business metrics like totals, averages, sums,
  counts grouped by business entities (region, customer, product, etc.).

- ROW_LEVEL:
  Questions asking for lists, detailed rows, or records.

- UNANSWERABLE:
  Questions not answerable using the database.

Question:
{question}

Return ONLY one word:
METADATA, AGGREGATION, ROW_LEVEL, or UNANSWERABLE.
"""

    response = client.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    return response.choices[0].message.content.strip()
