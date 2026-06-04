# AETHON OSS

AETHON OSS is a public, sanitized reference implementation of a local AI workspace:
an assistant that keeps durable Markdown memory, uses local models where possible,
and treats automation as a real maintainer workflow instead of a demo prompt.

The private AETHON workspace contains personal notes, local credentials, browser
profiles, social accounts, and machine-specific automation. This repository keeps
only the reusable, open-source-safe parts.

## Why It Exists

Most agent demos are stateless and cloud-bound. AETHON explores the opposite:

- durable memory as plain Markdown files
- local-first model routing with Ollama-compatible backends
- transparent daily logs and chronological memory links
- scriptable maintainer workflows for triage, publishing, and recovery
- small tools that are easy to inspect before they are trusted

## What Is Included

- `src/aethon_oss/` - small Python package for memory indexing and local RAG stubs
- `scripts/link-memory-days.ps1` - chronological Obsidian-style daily note linker
- `web/memory-graph.html` - standalone visual memory graph demo
- `examples/memory/` - sanitized daily memory examples
- `docs/` - architecture, security model, roadmap, and Codex for OSS application notes

## What Is Not Included

- private memory files
- browser profiles or cookies
- API keys, OAuth tokens, or social account automation credentials
- personal project notes
- generated videos/images or private knowledge-base documents

## Quick Start

```powershell
git clone https://github.com/<owner>/aethon-oss.git
cd aethon-oss
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .[dev]
python -m aethon_oss.cli scan examples/memory
```

Open `web/memory-graph.html` in a browser to see the visual memory demo.

## Project Status

This is an early public extraction from the working AETHON system. The goal is to
turn the proven private workflow into a reusable local-first agent framework for
maintainers, researchers, and tool builders.

## License

MIT
