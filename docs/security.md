# Security Model

The public repository is intentionally sanitized.

## Excluded From This Repository

- browser profiles
- cookies and session tokens
- API keys
- OAuth credentials
- private memory files
- private documents
- generated media with unknown provenance
- account-specific social automation state

## Automation Rules

Destructive workflows should:

1. require explicit confirmation
2. create a backup where feasible
3. log what changed
4. verify the external state after the action

## Maintainer Notes

Do not commit `.env`, profile directories, cookies, screenshots from private
sessions, or vector databases built from non-public documents.
