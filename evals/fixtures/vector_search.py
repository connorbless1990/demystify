import math
from typing import Sequence

def dot_product(a: Sequence[float], b: Sequence[float]) -> float:
    return sum(x * y for x, y in zip(a, b))

def magnitude(v: Sequence[float]) -> float:
    return math.sqrt(sum(x * x for x in v))

def cosine_similarity(a: Sequence[float], b: Sequence[float]) -> float:
    mag_a = magnitude(a)
    mag_b = magnitude(b)
    if mag_a == 0.0 or mag_b == 0.0:
        return 0.0
    return dot_product(a, b) / (mag_a * mag_b)

def rank_documents(
    query_vec: Sequence[float],
    docs: list[tuple[str, Sequence[float]]],
    top_k: int = 3,
    min_score: float = 0.25,
) -> list[tuple[str, float]]:
    scored = []
    for doc_id, vec in docs:
        score = cosine_similarity(query_vec, vec)
        if score >= min_score:
            scored.append((doc_id, score))
    scored.sort(key=lambda item: item[1], reverse=True)
    return scored[:top_k]
