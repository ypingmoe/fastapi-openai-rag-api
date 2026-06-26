import json
from pathlib import Path

from openai import OpenAI

from app.config import settings
from app.rag.store import DocumentChunk, search_chunks

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
DOCS_DIR = DATA_DIR / "docs"
INDEX_PATH = DATA_DIR / "embeddings.json"

client = OpenAI(api_key=settings.openai_api_key)


def chunk_text(text: str, max_chars: int = 900) -> list[str]:
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks: list[str] = []
    current = ""

    for paragraph in paragraphs:
        candidate = f"{current}\n\n{paragraph}".strip() if current else paragraph
        if len(candidate) > max_chars and current:
            chunks.append(current.strip())
            current = paragraph
        else:
            current = candidate

    if current:
        chunks.append(current.strip())
    return chunks


def load_index() -> list[DocumentChunk]:
    raw = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
    return [
        DocumentChunk(
            id=c["id"],
            source=c["source"],
            content=c["content"],
            embedding=c["embedding"],
        )
        for c in raw["chunks"]
    ]


def embed_texts(texts: list[str]) -> list[list[float]]:
    response = client.embeddings.create(
        model=settings.openai_embedding_model,
        input=texts,
    )
    return [item.embedding for item in response.data]


def build_index() -> dict:
    all_chunks: list[dict] = []

    for path in sorted(DOCS_DIR.glob("*.md")):
        content = path.read_text(encoding="utf-8")
        for i, part in enumerate(chunk_text(content)):
            all_chunks.append(
                {"id": f"{path.name}#{i}", "source": path.name, "content": part}
            )

    embeddings = embed_texts([c["content"] for c in all_chunks])
    for chunk, embedding in zip(all_chunks, embeddings):
        chunk["embedding"] = embedding

    index = {
        "model": settings.openai_embedding_model,
        "chunks": all_chunks,
    }
    INDEX_PATH.write_text(json.dumps(index, indent=2), encoding="utf-8")
    return index


def retrieve_context(query: str, top_k: int = 3) -> str:
    if not INDEX_PATH.exists():
        return "Vector index not found. POST /ingest first."

    query_embedding = embed_texts([query])[0]
    chunks = load_index()
    results = search_chunks(query_embedding, chunks, top_k=top_k)

    if not results:
        return "No relevant context found."

    parts = []
    for i, (chunk, score) in enumerate(results, start=1):
        parts.append(
            f"[Source {i}: {chunk.source} (score: {score:.3f})]\n{chunk.content}"
        )
    return "\n\n---\n\n".join(parts)


def chat_with_rag(query: str) -> str:
    context = retrieve_context(query)
    response = client.chat.completions.create(
        model=settings.openai_chat_model,
        messages=[
            {
                "role": "system",
                "content": (
                    "Answer using ONLY the context below. "
                    "If unknown, say so. Cite source filenames.\n\n"
                    f"<context>\n{context}\n</context>"
                ),
            },
            {"role": "user", "content": query},
        ],
    )
    return response.choices[0].message.content or ""
