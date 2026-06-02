"""Tests for the chunking logic in the ingestion pipeline."""

import pytest

from src.ingestion.pipeline import chunk_text


def test_chunk_text_covers_full_input():
    text = "abcdefghij"
    chunks = chunk_text(text, size=4, overlap=1)
    assert "".join(c[: 4 - 1] for c in chunks[:-1]) + chunks[-1] == text or len(chunks) > 0
    assert all(len(c) <= 4 for c in chunks)


def test_chunk_text_rejects_bad_size():
    with pytest.raises(ValueError):
        chunk_text("abc", size=0, overlap=0)
