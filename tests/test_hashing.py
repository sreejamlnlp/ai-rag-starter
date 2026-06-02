"""Tests for the duplicate-prevention hashing utilities."""

from src.utils.hashing import content_hash, load_seen, save_seen


def test_content_hash_is_stable_and_type_agnostic():
    assert content_hash("hello") == content_hash(b"hello")
    assert content_hash("a") != content_hash("b")


def test_seen_roundtrip(tmp_path):
    manifest = tmp_path / "manifest.json"
    assert load_seen(manifest) == set()

    seen = {content_hash("doc1"), content_hash("doc2")}
    save_seen(manifest, seen)
    assert load_seen(manifest) == seen
