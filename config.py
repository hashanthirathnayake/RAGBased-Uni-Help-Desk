
# content/drive/MyDrive/PakAngels-Cohort12GENAI&AgenticAI /Dec22_UniHelpDesk
# hint -  do not keep spaces for the folder path- it leads to 

from pathlib import Path

STORE_DIR = Path(__file__).parent / "vector_store"
INDEX_PATH = STORE_DIR / "index.faiss"
CHUNKS_PATH = STORE_DIR / "chunks.json"

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
GROQ_MODEL = "openai/gpt-oss-120b"

TOP_K = 4
MIN_SCORE = 0.30      # raise if off-topic text gets through, lower if real questions are rejected
NOT_FOUND = "I couldn't find this in the university documents"
