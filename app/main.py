from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.health import router as health_router
from app.routes.rag import router as rag_router

app = FastAPI(
    title="FastAPI OpenAI RAG API",
    description="Production-ready RAG API for document ingest, retrieval, and chat.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, tags=["health"])
app.include_router(rag_router, prefix="/api", tags=["rag"])
