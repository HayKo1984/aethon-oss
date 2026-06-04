# Architecture

AETHON OSS is organized around four small ideas.

## 1. Markdown Memory

Daily notes are append-only raw memory. Long-term memory is a curated layer built
from those daily files. This keeps memory inspectable and avoids hidden state.

## 2. Local-First Model Routing

The private AETHON system uses local models for low-latency and privacy-sensitive
tasks, and stronger cloud models only where necessary. The public repo exposes the
interfaces and patterns without shipping credentials or private model configs.

## 3. Scriptable Maintainer Workflows

Automation is treated as code:

- small scripts
- dry runs where possible
- backups before destructive actions
- explicit logs and verification

## 4. Visual Memory

The web memory graph turns daily logs into a navigable timeline. It is intentionally
standalone so it can be inspected without a server.
