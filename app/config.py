
import os
from pathlib import Path
from dotenv import load_dotenv

# Environment configuration
ENV_PATH = Path.home() / ".config/policy-assist-ai/.env"

load_dotenv(ENV_PATH)

APP_API_KEY = os.getenv("APP_API_KEY")

# AI model configuration
OPENAI_MODEL = os.getenv(
    "OPENAI_MODEL", "gpt-6.1-terra"
)

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL", "text-embedding-3-small"
)

# Project configuration
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DOCUMENTS_PATH = PROJECT_ROOT / "documents"

CHROMA_PATH = PROJECT_ROOT / "chroma_data"

COLLECTION_NAME = "insurance_policies"
