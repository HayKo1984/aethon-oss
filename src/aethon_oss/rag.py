from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DocumentChunk:
    source: Path
    index: int
    text: str


def chunk_text(text: str, *, max_chars: int = 1200, overlap: int = 120) -> list[str]:
    if max_chars <= 0:
        raise ValueError("max_chars must be positive")
    if overlap < 0 or overlap >= max_chars:
        raise ValueError("overlap must be >= 0 and smaller than max_chars")

    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = min(len(text), start + max_chars)
        chunks.append(text[start:end].strip())
        if end == len(text):
            break
        start = end - overlap
    return [chunk for chunk in chunks if chunk]


def chunk_markdown_file(path: Path, *, max_chars: int = 1200, overlap: int = 120) -> list[DocumentChunk]:
    text = path.read_text(encoding="utf-8")
    return [
        DocumentChunk(source=path, index=index, text=chunk)
        for index, chunk in enumerate(chunk_text(text, max_chars=max_chars, overlap=overlap))
    ]
