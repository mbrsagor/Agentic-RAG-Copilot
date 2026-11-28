# import uvicorn

# if __name__ == "__main__":
#     uvicorn.run("app.main:app", host="127.0.0.1", port=8080, reload=True)

from app.services.ingestion import load_file
from pathlib import Path

docs = load_file(Path("data/sample_kb/company_it_handbook.md"))

print(docs)
