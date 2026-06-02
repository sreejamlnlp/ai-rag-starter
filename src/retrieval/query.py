"""Query / search pipeline.

Given a user question, retrieve the most relevant chunks from the vector
store and (optionally) compose an answer with an LLM. The retrieval and
generation calls are marked integration points so the flow runs end-to-end
as a stub before any provider is wired in.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass

from src.config import settings

logger = logging.getLogger(__name__)


@dataclass
class Result:
    text: str
    score: float
    source: str


def search(question: str, top_k: int = 5) -> list[Result]:
    """Return the top_k most relevant chunks for the question.

    TODO: implement with your vector store, e.g. Chroma:
        client = chromadb.PersistentClient(path=...)
        collection = client.get_collection(settings.vector_db_collection)
        hits = collection.query(query_texts=[question], n_results=top_k)
    """
    if not question.strip():
        raise ValueError("question must not be empty")
    logger.info("[stub] search(top_k=%d) for: %r", top_k, question)
    _ = settings.vector_db_collection  # referenced for clarity
    return []


def answer(question: str, top_k: int = 5) -> str:
    """Retrieve context and compose an answer (stubbed generation step)."""
    results = search(question, top_k=top_k)
    if not results:
        return "No indexed content yet. Run the ingestion pipeline first."
    context = "\n\n".join(r.text for r in results)
    logger.info("[stub] Would call the LLM with %d context chars.", len(context))
    return "[stub answer] LLM generation not yet wired in."


if __name__ == "__main__":
    import sys

    from src.logging_config import configure_logging

    configure_logging()
    q = " ".join(sys.argv[1:]) or "What is this project about?"
    print(answer(q))
