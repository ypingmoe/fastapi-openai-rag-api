# FastAPI RAG API

This service exposes REST endpoints for document ingestion, vector retrieval, and grounded chat.

## Endpoints

- `GET /health` — health check
- `POST /api/ingest` — embed all markdown in `data/docs/`
- `GET /api/retrieve?q=...` — retrieve context only
- `POST /api/chat` — RAG chat with answer + context

## Quick start

```bash
git clone https://github.com/ypingmoe/fastapi-openai-rag-api.git
cd fastapi-openai-rag-api
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Then ingest docs:

```bash
curl -X POST http://127.0.0.1:8000/api/ingest
curl -X POST http://127.0.0.1:8000/api/chat -H "Content-Type: application/json" -d "{\"query\":\"What is RAG?\"}"
```

Open Swagger UI at http://127.0.0.1:8000/docs
