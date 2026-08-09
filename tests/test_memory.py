from pathlib import Path

from kairon_oss.memory import scan_memory_days
from kairon_oss.rag import chunk_text


def test_scan_memory_days():
    days = scan_memory_days(Path("examples/memory"))
    assert [day.date for day in days] == ["2026-06-01", "2026-06-02"]
    assert days[0].sections


def test_chunk_text_overlap():
    chunks = chunk_text("abcdefghijklmnopqrstuvwxyz", max_chars=10, overlap=2)
    assert chunks == ["abcdefghij", "ijklmnopqr", "qrstuvwxyz"]
