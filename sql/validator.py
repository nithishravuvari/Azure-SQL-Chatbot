import re

FORBIDDEN_KEYWORDS = [
    "INSERT", "UPDATE", "DELETE", "DROP", "ALTER",
    "TRUNCATE", "MERGE", "EXEC", "EXECUTE"
]

def clean_sql(sql: str) -> str:
    """
    Removes markdown code fences and extra whitespace.
    """
    sql = sql.strip()

    # Remove ```sql and ``` fences
    sql = re.sub(r"^```sql", "", sql, flags=re.IGNORECASE).strip()
    sql = re.sub(r"^```", "", sql).strip()
    sql = re.sub(r"```$", "", sql).strip()

    return sql

def validate_sql(sql: str) -> str:
    sql = clean_sql(sql)
    sql_upper = sql.upper()

    # Must start with SELECT
    if not sql_upper.startswith("SELECT"):
        raise ValueError("Only SELECT queries are allowed.")

    # Block forbidden keywords
    for keyword in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{keyword}\b", sql_upper):
            raise ValueError(f"Forbidden SQL keyword detected: {keyword}")

    return sql
