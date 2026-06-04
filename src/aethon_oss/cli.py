from __future__ import annotations

import argparse
import json
from pathlib import Path

from .memory import scan_memory_days
from .rag import chunk_markdown_file


def scan_command(args: argparse.Namespace) -> int:
    days = scan_memory_days(Path(args.memory_dir))
    payload = [
        {
            "date": day.date,
            "path": str(day.path),
            "word_count": day.word_count,
            "sections": list(day.sections),
        }
        for day in days
    ]
    print(json.dumps(payload, indent=2))
    return 0


def chunk_command(args: argparse.Namespace) -> int:
    chunks = chunk_markdown_file(Path(args.path), max_chars=args.max_chars, overlap=args.overlap)
    payload = [{"source": str(chunk.source), "index": chunk.index, "text": chunk.text} for chunk in chunks]
    print(json.dumps(payload, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="aethon-oss")
    sub = parser.add_subparsers(dest="command", required=True)

    scan = sub.add_parser("scan", help="Scan Markdown daily memory files.")
    scan.add_argument("memory_dir")
    scan.set_defaults(func=scan_command)

    chunk = sub.add_parser("chunk", help="Chunk a Markdown file for local RAG experiments.")
    chunk.add_argument("path")
    chunk.add_argument("--max-chars", type=int, default=1200)
    chunk.add_argument("--overlap", type=int, default=120)
    chunk.set_defaults(func=chunk_command)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
