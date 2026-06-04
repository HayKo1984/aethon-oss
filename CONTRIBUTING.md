# Contributing

Thanks for helping improve AETHON OSS.

## Principles

- Keep private data out of the repository.
- Prefer small, auditable tools over opaque automation.
- Add tests for behavior that changes memory parsing, chunking, or workflow state.
- Document destructive or account-facing automation before adding it.

## Local Development

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .[dev]
pytest -q
ruff check .
```

## Pull Requests

Please include:

- what changed
- why it changed
- how you tested it
- any security or privacy considerations
