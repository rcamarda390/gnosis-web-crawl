---
title: "Troubleshooting"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Troubleshooting."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-troubleshooting-2.md
---

# Troubleshooting

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/troubleshooting.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Troubleshooting.

Common failure modes, what they mean, and how to recover. Run
gnosis-mcp check first — it often names the problem in one line.

## Install

### ERROR: Could not find a version that satisfies the requirement gnosis-mcp
You're on Python < 3.11. python --version should report 3.11 or newer.

### ImportError: sqlite3 or cannot load sqlite-vec
Your Python's sqlite3 was built against an old SQLite (< 3.42) without
loadable extensions. Options:

1. Upgrade Python from python.org (ships a recent sqlite).
2. Use Postgres — pip install gnosis-mcp[postgres] then set
   GNOSIS_MCP_DATABASE_URL=postgresql://….
3. On Linux distros, install libsqlite3-dev and rebuild Python.

### no such module: fts5 (or check reports FTS5: not initialized)
Keyword search needs SQLite FTS5, which is compiled into the SQLite that
ships with your Python — it is not something gnosis-mcp can add at runtime.
The first init-db / ingest fails on the `CREATE VIRTUAL TABLE … USING
fts5 statement; afterwards check exits 1 naming FTS5 index` as missing.
Confirm the build directly (same Python that runs gnosis-mcp):

```bash
python -c "import sqlite3; sqlite3.connect(':memory:').execute('CREATE VIRTUAL TABLE t USING fts5(x)')"
```

Exit 0 means FTS5 is present; no such module: fts5 means it is not. Options:

1. Use a Python that ships FTS5 — the python.org installer, a `uv python
   install-managed CPython, or a distro Python built with --enable-fts5`.
   Minimal or embedded distributions (and some stripped-down Windows builds)
   omit it.
2. Use Postgres instead — pip install gnosis-mcp[postgres], set
   GNOSIS_MCP_DATABASE_URL, then init-db + ingest. tsvector needs no
   FTS5.

### ONNXRuntimeError: LoadLibrary failed
ONNX Runtime couldn't load its native binary. Usually a mismatch between
onnxruntime and glibc on very old Linux. Options:

- pip install onnxruntime==1.17.* to pin a version with wider glibc
  support.
- Switch to a remote embed provider (set GNOSIS_MCP_EMBED_PROVIDER=openai
  or ollama) — avoids the native dep entirely.

## Database

### gnosis-mcp check reports *no such table: documentation_chunks*
You haven't initialised the database. Run gnosis-mcp init-db once.

### check exits 1 on a brand-new database
Nothing is wrong yet. Until init-db (or a first ingest, which creates the
schema itself) has run, check reports the schema as missing:

```
Result: unhealthy — schema not initialized; missing: chunks table, FTS5 index, links table (exit 1).
```

Run gnosis-mcp init-db, then gnosis-mcp check again — it should print
FTS5: ready and end with Result: healthy (exit 0). That exit code is what
setup scripts and agents should gate on.

### gnosis-mcp check reports *vec0 table not present* (SQLite)
You installed the core package without embeddings. This is fine if you're
only using keyword search. To enable hybrid:

```bash
pip install "gnosis-mcp[embeddings]"
gnosis-mcp init-db   # re-run; idempotent, creates vec0 table
```

### Postgres: *extension "vector" is not available*
pgvector isn't installed on your Postgres server.

- Docker: use pgvector/pgvector:pg15 instead of postgres:15.
- Managed DB (Supabase, Neon, RDS): enable pgvector in the extensions
  panel (most managed providers support it).
- Bare-metal: install from source
  (https://github.com/pgvector/pgvector).

Then: CREATE EXTENSION vector; in your database, re-run gnosis-mcp init-db.

### *could not read a page from server* / pool saturation
pool_max=3 (default) is small for heavy write loads. Raise it:

```bash
export GNOSIS_MCP_POOL_MAX=15
```
