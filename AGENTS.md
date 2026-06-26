# Agent instructions

- Python 3.11+; use type hints and Pydantic models for request/response bodies.
- OpenAI calls go through `app/rag/pipeline.py` only.
- Never commit `.env` or `data/embeddings.json`.
- Run ingest via `POST /api/ingest` after updating `data/docs/`.
- Keep routes thin; business logic stays in `app/rag/`.
