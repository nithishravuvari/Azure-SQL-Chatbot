from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from api.models import QueryRequest, QueryResponse, HealthResponse, ErrorResponse
from services.text_to_sql import run_text_to_sql_pipeline
from llm.openai_client import get_openai_client
from sql.executor import execute_sql
from core.config import AZURE_OPENAI_DEPLOYMENT

app = FastAPI(
    title="Azure SQL Chatbot API",
    description="Natural language querying over Azure SQL Database",
    version="1.0.0"
)


# -------------------------
# POST /query
# -------------------------
@app.post(
    "/query",
    response_model=QueryResponse,
    responses={400: {"model": ErrorResponse}, 500: {"model": ErrorResponse}}
)
def query(request: QueryRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    result = run_text_to_sql_pipeline(question)

    if "Pipeline error" in result.get("answer", ""):
        return JSONResponse(
            status_code=500,
            content={"error": "Pipeline failed", "detail": result["answer"]}
        )

    return QueryResponse(
        question=result.get("question", question),
        query_type=result.get("query_type"),
        sql=result.get("sql"),
        answer=result.get("answer", ""),
        rows=[list(row) for row in result.get("rows", [])] if result.get("rows") else None
    )


# -------------------------
# GET /health
# -------------------------
@app.get(
    "/health",
    response_model=HealthResponse,
    responses={503: {"model": ErrorResponse}}
)
def health():
    openai_status = "ok"
    db_status = "ok"

    # Check OpenAI
    try:
        client = get_openai_client()
        client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT,
            messages=[{"role": "user", "content": "ping"}],
            max_tokens=1
        )
    except Exception as e:
        openai_status = f"error: {str(e)}"

    # Check Database
    try:
        execute_sql("SELECT 1")
    except Exception as e:
        db_status = f"error: {str(e)}"

    overall = "ok" if openai_status == "ok" and db_status == "ok" else "degraded"

    if overall == "degraded":
        return JSONResponse(
            status_code=503,
            content={
                "status": overall,
                "openai": openai_status,
                "database": db_status
            }
        )

    return HealthResponse(
        status=overall,
        openai=openai_status,
        database=db_status
    )