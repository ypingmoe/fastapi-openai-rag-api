# FastAPI OpenAI RAG API

> Production-ready FastAPI REST API for document ingestion, vector retrieval, and RAG chat — integrate AI search into any website or SaaS backend.

[![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://python.org)
[![OpenAI](https://img.shields.io/badge/OpenAI-RAG-412991?logo=openai)](https://openai.com)

## Quickstart

```bash
git clone https://github.com/ypingmoe/fastapi-openai-rag-api.git
cd fastapi-openai-rag-api
python -m venv .venv
source .venv/bin/activate          # macOS/Linux
# .venv\Scripts\activate           # Windows
pip install -r requirements.txt
cp .env.example .env               # add OPENAI_API_KEY
uvicorn app.main:app --reload
```

**Ingest docs → chat:**

```bash
curl -X POST http://127.0.0.1:8000/api/ingest
curl -X POST http://127.0.0.1:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"query": "What is RAG and when should I use it?"}'
```

Interactive docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## API endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/health` | Health check |
| `POST` | `/api/ingest` | Embed markdown docs from `data/docs/` |
| `GET` | `/api/retrieve?q=...` | Retrieve context chunks only |
| `POST` | `/api/chat` | Full RAG pipeline — retrieval + grounded answer |

## Architecture

```
POST /api/ingest  → chunk docs → OpenAI embeddings → data/embeddings.json
POST /api/chat    → embed query → cosine search → OpenAI chat with context
```

Designed as a backend you can call from **Next.js**, **React**, mobile apps, or internal tools.

## Production upgrades

- Replace JSON index with **PostgreSQL + pgvector** or **Pinecone**
- Add **API key auth** and **rate limiting**
- Add **eval harness** for retrieval quality
- Deploy on **Railway**, **Fly.io**, or **AWS ECS**

## Environment variables

| Variable | Required | Default |
|----------|----------|---------|
| `OPENAI_API_KEY` | Yes | — |
| `OPENAI_CHAT_MODEL` | No | `gpt-4o-mini` |
| `OPENAI_EMBEDDING_MODEL` | No | `text-embedding-3-small` |

## Topics

`fastapi` · `python` · `rag` · `openai` · `llm` · `vector-search` · `retrieval-augmented-generation` · `rest-api` · `chatbot` · `embeddings` · `ai-integration` · `backend` · `semantic-search` · `document-qa` · `llmops` · `api` · `machine-learning` · `nlp` · `saas` · `ai-engineering`

## Author

Built by [@ypingmoe](https://github.com/ypingmoe) — AI integration engineer.  
Website: [yping.yieldlyx.org](https://yping.yieldlyx.org)

## License

MIT
