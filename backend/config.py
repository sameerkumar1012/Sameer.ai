import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

# Repo root, so paths work no matter which directory uvicorn is started from.
BASE_DIR = Path(__file__).resolve().parent.parent

# ------------------------
# Gemini
# ------------------------

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "gemini-embedding-001"
)

LLM_MODEL = os.getenv(
    "LLM_MODEL",
    "gemini-2.5-flash"
)

# ------------------------
# Groq (fallback)
# ------------------------

# Optional. Used only if the Gemini call in llm_service.py fails, so a
# single provider's rate limit or outage doesn't take the chatbot down.

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

# ------------------------
# Database
# ------------------------

# Optional. Without it the FAQ cache is skipped and every question goes
# straight to RAG — slower and pricier, but the service still answers.
# Never hardcode a fallback here; it would end up in git history.

DATABASE_URL = os.getenv("DATABASE_URL")

# ------------------------
# Retrieval
# ------------------------

TOP_K = int(os.getenv("TOP_K", 5))

FAQ_THRESHOLD = float(os.getenv("FAQ_THRESHOLD", 0.4))

# ------------------------
# Vector Store
# ------------------------

VECTOR_INDEX = BASE_DIR / "vector.index"

METADATA_FILE = BASE_DIR / "metadata.pkl"

KNOWLEDGE_DIR = BASE_DIR / "knowledge"

# ------------------------
# Web access
# ------------------------

# Comma-separated list of browser origins allowed to call this API directly.
# The portfolio site proxies server-side and does not need to be listed.

ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")
    if origin.strip()
]

# Optional. When set, callers must send it as the X-Portfolio-Secret header.

SHARED_SECRET = os.getenv("BACKEND_SHARED_SECRET")
