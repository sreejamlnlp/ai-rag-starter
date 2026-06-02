"""Content hashing used for duplicate-processing prevention.

The ingestion pipeline records a stable hash of each source document so the
same content is never embedded twice. This module keeps that logic isolated
and easy to test.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


def content_hash(data: str | bytes) -> str:
    """Return a stable SHA-256 hex digest for the given content."""
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def load_seen(manifest_path: Path) -> set[str]:
    """Load the set of already-processed content hashes from a manifest."""
    if not manifest_path.exists():
        return set()
    with manifest_path.open("r", encoding="utf-8") as fh:
        return set(json.load(fh))


def save_seen(manifest_path: Path, seen: set[str]) -> None:
    """Persist the set of processed content hashes."""
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    with manifest_path.open("w", encoding="utf-8") as fh:
        json.dump(sorted(seen), fh, indent=2)
