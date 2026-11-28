from pathlib import Path
from app.services.ingestion import load_file, chunk_documents

BASE_DIR = Path(__file__).resolve().parent

file_path = BASE_DIR / "app" / "data" / "sample_kb" / "company_it_handbook.md"

docs = load_file(file_path)
docs = chunk_documents(docs)

print(docs)
print(len(docs))
