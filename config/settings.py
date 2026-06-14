import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / "config" / ".env"

load_dotenv(dotenv_path=ENV_PATH)

class Settings:
    
    EMBEDDING_MODEL=os.getenv("EMBEDDING_MODEL")
    BASE_MODEL=os.getenv("BASE_MODEL","")
    MAIN_MODEL=os.getenv("MAIN_MODEL","")
    EMBEDDING_MODEL_API_KEY= os.getenv("HF_API_KEY")
    LLM_MODEL=os.getenv("LLM_MODEL")
    LLM_MODEL_API_KEY=os.getenv("GROQ_API_KEY")
    TOP_SEARCH=os.getenv("TOP_SEARCH",1)
    MAX_QUERY_LENGTH=os.getenv("MAX_QUERY_LENGTH",5000)
    MAX_RESPONSE_LENGTH=os.getenv("MAX_RESPONSE_LENGTH",15000)
    SHORT_TERM_MEMORY_CAPACITY= os.getenv("SHORT_TERM_MEMORY_CAPACITY",5)
    TOKENIZER_MODEL=os.getenv("TOKENIZER_MODEL","")
    TOOL_RESPONSE_MAX_TOKENS=os.getenv("TOOL_RESPONSE_MAX_TOKENS","")
    RAG_CONTEXT_MAX_TOKENS=os.getenv("RAG_CONTEXT_MAX_TOKENS","")
    SHORT_MEMORY_MAX_TOKENS=os.getenv("SHORT_MEMORY_MAX_TOKENS","")
    LONG_MEMORY_MAX_TOKENS=os.getenv("LONG_MEMORY_MAX_TOKENS","")
    DELAY=os.getenv("DELAY","")
    MAX_RETRIES=os.getenv("MAX_RETRIES","")
    MAX_FAILURE_COUNT=os.getenv("MAX_FAILURE_COUNT","")
    RECOVERY_TIMEOUT=os.getenv("RECOVERY_TIMEOUT","")
    COMPLEXITY_THRESHOLD = os.getenv("COMPLEXITY_THRESHOLD","")