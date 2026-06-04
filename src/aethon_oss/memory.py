from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re


DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HEADING_RE = re.compile(r"^#\s+(\d{4}-\d{2}-\d{2})\s*$", re.MULTILINE)


@dataclass(frozen=True)
class MemoryDay:
    date: str
    path: Path
    title: str
    word_count: int
    sections: tuple[str, ...]


def read_memory_day(path: Path) -> MemoryDay:
    text = path.read_text(encoding="utf-8")
    match = HEADING_RE.search(text)
    date = match.group(1) if match else path.stem
    title = f"Memory {date}"
    sections = tuple(
        line[3:].strip()
        for line in text.splitlines()
        if line.startswith("## ") and line[3:].strip()
    )
    words = re.findall(r"\b[\w-]+\b", text, flags=re.UNICODE)
    return MemoryDay(
        date=date,
        path=path,
        title=title,
        word_count=len(words),
        sections=sections,
    )


def scan_memory_days(memory_dir: Path) -> list[MemoryDay]:
    files = sorted(path for path in memory_dir.glob("*.md") if DATE_RE.match(path.stem))
    return [read_memory_day(path) for path in files]


def chronological_links(days: list[MemoryDay]) -> dict[Path, str]:
    links: dict[Path, str] = {}
    for index, day in enumerate(days):
        parts: list[str] = []
        if index > 0:
            prev = days[index - 1].date
            parts.append(f"[[memory/{prev}|Previous Day]]")
        if index < len(days) - 1:
            nxt = days[index + 1].date
            parts.append(f"[[memory/{nxt}|Next Day]]")
        links[day.path] = " | ".join(parts)
    return links
