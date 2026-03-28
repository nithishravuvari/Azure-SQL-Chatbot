from llm.openai_client import get_openai_client
from core.config import AZURE_OPENAI_DEPLOYMENT

def generate_answer(question: str, columns, rows) -> str:
    client = get_openai_client()

    data_text = " | ".join(columns) + "\n"
    for row in rows:
        data_text += " | ".join(str(v) for v in row) + "\n"

    prompt = f"""
You are a data analyst assistant.

User question:
{question}

SQL result data:
{data_text}

Rules:
- Answer ONLY using the SQL result data.
- Be concise and business-friendly.
- Do NOT make up numbers.
"""

    response = client.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=[
            {"role": "system", "content": "You convert SQL results into natural language answers."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content.strip()
