from dataclasses import dataclass


@dataclass
class DocumentChunk:
    id: str
    source: str
    content: str
    embedding: list[float]


def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(x * x for x in b) ** 0.5
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def search_chunks(
    query_embedding: list[float],
    chunks: list[DocumentChunk],
    top_k: int = 3,
) -> list[tuple[DocumentChunk, float]]:
    scored = [(c, cosine_similarity(query_embedding, c.embedding)) for c in chunks]
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:top_k]
