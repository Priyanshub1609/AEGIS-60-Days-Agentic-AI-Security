from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# data storage directory
DATA_DIR = BASE_DIR / "data"

# SQLite database location
DATABASE_PATH = DATA_DIR / "aegis_memory.db"

# Embedding model configuration
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Embedding vector dimensions
EMBEDDING_DIMENSIONS = 384

# Maximum memories to retrieve
MAX_RETRIEVED_MEMORIES = 5

# Ensure data directory exists
DATA_DIR.mkdir(parents=True,exist_ok=True)