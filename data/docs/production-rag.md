# Production RAG Checklist

When integrating this API into a website or SaaS product:

1. **Authentication** - protect `/api/chat` and `/api/ingest` with API keys or JWT
2. **Rate limiting** - per-user quotas on OpenAI calls
3. **Vector DB** - replace JSON index with pgvector or Pinecone at scale
4. **Evals** - test retrieval quality with golden questions
5. **Observability** - log latency, token usage, and retrieval scores

This demo uses a file-based index for simplicity. Swap `app/rag/pipeline.py` storage layer for production.
