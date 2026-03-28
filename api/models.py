from pydantic import BaseModel
from typing import Optional, List, Any


class QueryRequest(BaseModel):
    question: str

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"question": "Which region has the highest sales?"}
            ]
        }
    }


class QueryResponse(BaseModel):
    question: str
    query_type: Optional[str] = None
    sql: Optional[str] = None
    answer: str
    rows: Optional[List[Any]] = None


class HealthResponse(BaseModel):
    status: str
    openai: str
    database: str


class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None