from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.rag.pipeline import build_index, chat_with_rag, retrieve_context

router = APIRouter()


class ChatRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=4000)


class ChatResponse(BaseModel):
    answer: str
    context: str


@router.post("/chat", response_model=ChatResponse)
def chat(body: ChatRequest) -> ChatResponse:
    context = retrieve_context(body.query)
    answer = chat_with_rag(body.query)
    return ChatResponse(answer=answer, context=context)


@router.post("/ingest")
def ingest() -> dict:
    index = build_index()
    return {"status": "ok", "chunks": len(index["chunks"])}


@router.get("/retrieve")
def retrieve(q: str, top_k: int = 3) -> dict:
    return {"query": q, "context": retrieve_context(q, top_k=top_k)}
