import pymssql
from core.config import (
    AZURE_SQL_SERVER,
    AZURE_SQL_DATABASE,
    AZURE_SQL_USERNAME,
    AZURE_SQL_PASSWORD
)

MAX_ROWS = 500

def execute_sql(query: str) -> tuple[list, list]:
    try:
        with pymssql.connect(
            server=AZURE_SQL_SERVER,
            database=AZURE_SQL_DATABASE,
            user=AZURE_SQL_USERNAME,
            password=AZURE_SQL_PASSWORD,
            port=1433,
            tds_version="7.4",
            conn_properties="Encrypt=yes;TrustServerCertificate=no;"
        ) as conn:
            cursor = conn.cursor()
            cursor.execute(query)

            columns = [desc[0] for desc in cursor.description]
            rows = cursor.fetchmany(MAX_ROWS)

            if len(rows) == MAX_ROWS:
                print(f"[WARNING] Result truncated to {MAX_ROWS} rows.")

        return columns, rows

    except Exception as e:
        raise RuntimeError(f"Database execution error: {str(e)}") from e