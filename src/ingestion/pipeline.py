"""Document ingestion pipeline.

Walks the data directory, skips already-processed content (duplicate
prevention via content hashing), chunks new documents, and hands the chunks
to a vector store. The embedding/vector-store calls are intentionally left as
clearly marked integration points so you can wire in your provider of choice
(Chroma + OpenAI by default) without changing the surrounding flow.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path

from src.config import settings
from src.utils.hashing import content_hash, load_seen, save_seen

logger = logging.getLogger(__name__)

MANIFEST_NAME = "processed_manifest.json"
SUPPORTED_SUFFIXES = {".txt", ".md"}


@dataclass
class Chunk:
    source: str
    index: int
    text: str


def chunk_text(text: str, size: int, overlap: int) -> list[str]:
    """Split text into overlapping windows. Simple, dependency-free baseline."""
    if size <= 0:
        raise ValueError("chunk size must be positive")
    overlap = max(0, min(overlap, size - 1))
    step = size - overlap
    return [text[i : i + size] for i in range(0, max(len(text), 1), step) if text[i : i + size]]


def discover_documents(data_dir: Path) -> list[Path]:
    """Return supported source files under the data directory."""
    if not data_dir.exists():
        logger.warning("Data dir %s does not exist; nothing to ingest.", data_dir)
        return []
    return [p for p in sorted(data_dir.rglob("*")) if p.suffix.lower() in SUPPORTED_SUFFIXES]


def run(data_dir: Path | None = None) -> int:
    """Ingest new documents. Returns the number of chunks produced.

    Duplicate prevention: each document's content hash is checked against a
    manifest; unchanged documents are skipped.
    """
    data_dir = data_dir or settings.resolve(settings.data_dir)
    manifest_path = settings.resolve(settings.vector_db_dir) / MANIFEST_NAME
    seen = load_seen(manifest_path)

    new_chunks: list[Chunk] = []
    for doc in discover_documents(data_dir):
        try:
            raw = doc.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            logger.error("Skipping %s: %s", doc, exc)
            continue

        digest = content_hash(raw)
        if digest in seen:
            logger.info("Skip (already processed): %s", doc.name)
            continue

        pieces = chunk_text(raw, settings.chunk_size, settings.chunk_overlap)
        new_chunks.extend(
            Chunk(source=str(doc), index=i, text=t) for i, t in enumerate(pieces)
        )
        seen.add(digest)
        logger.info("Queued %d chunks from %s", len(pieces), doc.name)

    if new_chunks:
        _upsert_to_vector_store(new_chunks)
        save_seen(manifest_path, seen)

    logger.info("Ingestion complete: %d new chunks.", len(new_chunks))
    return len(new_chunks)


def _upsert_to_vector_store(chunks: list[Chunk]) -> None:
    """Integration point: embed chunks and upsert into the vector store.

    TODO: implement with your stack, e.g.:
        import chromadb
        client = chromadb.PersistentClient(path=str(settings.resolve(settings.vector_db_dir)))
        collection = client.get_or_create_collection(settings.vector_db_collection)
        collection.upsert(ids=..., documents=[c.text for c in chunks], metadatas=...)
    """
    logger.info("[stub] Would upsert %d chunks to the vector store.", len(chunks))


if __name__ == "__main__":
    from src.logging_config import configure_logging

    configure_logging()
    run()
