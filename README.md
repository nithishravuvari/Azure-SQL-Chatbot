# Azure SQL Chatbot

A natural language chatbot that converts plain English questions into SQL queries and returns human-readable answers — powered by **Azure OpenAI** and **Azure SQL Database**.

---

## Screenshots
 
### Streamlit Chat UI
![Streamlit Chat UI](screenshots/chatbot-ui.png)
 
### FastAPI Docs
![FastAPI Docs](screenshots/fastapi-docs.png)
 
---

## Demo

| Question | Query Type | Answer |
|---|---|---|
| Which region has the highest sales? | AGGREGATION | The North region has the highest sales, totaling $3,297.00 |
| List all products in the Electronics category | ROW_LEVEL | Laptop Pro 15, Wireless Headphones, Smartphone X, Bluetooth Speaker |
| How many rows are there in each table? | METADATA | regions: 4, customers: 10, orders: 20... |
| What is the weather today? | UNANSWERABLE | This question cannot be answered using the available database |

---

## Architecture

```
User Question
     ↓
Query Classifier (Azure OpenAI)
     ↓
┌─────────────────────────────────┐
│  METADATA   │  AGGREGATION      │
│  ↓          │  ROW_LEVEL        │
│  Hardcoded  │  ↓                │
│  SQL        │  Azure OpenAI     │
│  Template   │  (Text → SQL)     │
└─────────────────────────────────┘
     ↓
SQL Validator (safety layer)
     ↓
Azure SQL Database (read-only)
     ↓
Azure OpenAI (Results → Answer)
     ↓
Natural Language Response
```

---

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.12 |
| LLM | Azure OpenAI (gpt-4o-mini) |
| Database | Azure SQL Database |
| API | FastAPI |
| UI | Streamlit |
| DB Connectivity | pyodbc + ODBC Driver 18 |
| Environment | python-dotenv |

---

## Project Structure

```
Azure-SQL-Chatbot/
├── api/
│   ├── models.py          # Pydantic request/response models
│   └── app.py             # FastAPI endpoints
├── core/
│   ├── config.py          # Environment variable loading
│   └── prompts.py         # System prompts for LLM
├── llm/
│   └── openai_client.py   # Azure OpenAI client (singleton)
├── services/
│   ├── query_classifier.py   # Classifies question intent
│   ├── text_to_sql.py        # End-to-end pipeline orchestration
│   └── answer_generator.py   # SQL results → natural language
├── sql/
│   ├── schema.py          # Database schema for LLM context
│   ├── validator.py       # SQL safety validation
│   ├── executor.py        # Azure SQL execution
│   └── templates.py       # Hardcoded SQL for metadata queries
├── main.py                # Interactive terminal loop
├── streamlit_app.py       # Browser chat UI
└── requirements.txt
```

---

## Key Design Decisions

- **Text-to-SQL over RAG** — data is structured and numeric, SQL is more accurate than vector search
- **Query classifier** — routes questions to hardcoded templates (METADATA) or LLM generation (AGGREGATION/ROW_LEVEL), avoiding unnecessary LLM calls
- **Schema-aware prompting** — full schema with data types, FK relationships, and example values passed to LLM to prevent hallucinations
- **SQL validation layer** — blocks forbidden keywords (DROP, DELETE, etc.), comment injections, and stacked queries before execution
- **Read-only database user** — enforced at the DB level, not just in code

---

## Getting Started

### Prerequisites

- Python 3.12
- Azure OpenAI resource with `gpt-4o-mini` deployed
- Azure SQL Database
- ODBC Driver 18 for SQL Server

### Installation

```bash
git clone https://github.com/nithishravuvari/Azure-SQL-Chatbot.git
cd Azure-SQL-Chatbot
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the project root:

```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_API_VERSION=2024-12-01-preview
AZURE_OPENAI_DEPLOYMENT=gpt-4o-mini

AZURE_SQL_SERVER=your-server.database.windows.net
AZURE_SQL_DATABASE=your-database
AZURE_SQL_USERNAME=your-username
AZURE_SQL_PASSWORD=your-password
```

### Running

**Terminal loop:**
```bash
python main.py
```

**REST API** (runs on `http://localhost:8000`):
```bash
uvicorn api.app:app --reload
```

**Browser UI** (runs on `http://localhost:8501`):
```bash
streamlit run streamlit_app.py
```

> Note: The Streamlit UI requires the FastAPI server to be running.

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/query` | Submit a natural language question |
| GET | `/health` | Check API and database connectivity |
| GET | `/docs` | Interactive API documentation |

### Example Request

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question": "Which region has the highest sales?"}'
```

### Example Response

```json
{
  "question": "Which region has the highest sales?",
  "query_type": "AGGREGATION",
  "sql": "SELECT TOP 1 r.region_name, SUM(o.total_amount) AS total_sales FROM regions r JOIN customers c ON r.region_id = c.region_id JOIN orders o ON c.customer_id = o.customer_id GROUP BY r.region_name ORDER BY total_sales DESC",
  "answer": "The North region has the highest sales, totaling $3,297.00.",
  "rows": [["North", "3297.00"]]
}
```

---

## Database Schema

The database (`company_analytics_db`) contains 8 tables:

`regions` · `customers` · `categories` · `products` · `orders` · `order_items` · `payments` · `employees`

---

## Safety Features

- SQL validation blocks `DROP`, `DELETE`, `INSERT`, `UPDATE`, `ALTER`, `TRUNCATE`, `EXEC`
- Comment injection prevention (`--` and `/* */` stripping)
- Stacked query prevention (semicolon blocking)
- Result row limit (500 rows max)
- Read-only database user enforcement