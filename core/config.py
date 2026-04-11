import os
from dotenv import load_dotenv

load_dotenv()

def _get(key: str) -> str:
    # Try Streamlit secrets first (cloud), fall back to .env (local)
    try:
        import streamlit as st
        return st.secrets[key]
    except Exception:
        return os.getenv(key)

AZURE_OPENAI_ENDPOINT   = _get("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_KEY    = _get("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_API_VERSION = _get("AZURE_OPENAI_API_VERSION")
AZURE_OPENAI_DEPLOYMENT = _get("AZURE_OPENAI_DEPLOYMENT")

AZURE_SQL_SERVER   = _get("AZURE_SQL_SERVER")
AZURE_SQL_DATABASE = _get("AZURE_SQL_DATABASE")
AZURE_SQL_USERNAME = _get("AZURE_SQL_USERNAME")
AZURE_SQL_PASSWORD = _get("AZURE_SQL_PASSWORD")

_required = {
    "AZURE_OPENAI_ENDPOINT": AZURE_OPENAI_ENDPOINT,
    "AZURE_OPENAI_API_KEY": AZURE_OPENAI_API_KEY,
    "AZURE_OPENAI_API_VERSION": AZURE_OPENAI_API_VERSION,
    "AZURE_OPENAI_DEPLOYMENT": AZURE_OPENAI_DEPLOYMENT,
    "AZURE_SQL_SERVER": AZURE_SQL_SERVER,
    "AZURE_SQL_DATABASE": AZURE_SQL_DATABASE,
    "AZURE_SQL_USERNAME": AZURE_SQL_USERNAME,
    "AZURE_SQL_PASSWORD": AZURE_SQL_PASSWORD,
}

_missing = [k for k, v in _required.items() if not v]
if _missing:
    raise EnvironmentError(f"Missing required environment variables: {', '.join(_missing)}")