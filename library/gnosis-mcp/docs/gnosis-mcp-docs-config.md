---
title: "Configuration Reference"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/config.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Configuration Reference."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config-2.md
---

# Configuration Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/config.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Configuration Reference.

Every knob gnosis-mcp exposes lives under an environment variable prefixed
GNOSIS_MCP_*. There is no TOML/YAML config file. Philosophy:

- Zero config is the default — running gnosis-mcp serve with no env set
  boots SQLite at ~/.local/share/gnosis-mcp/docs.db and serves stdio.
- Every override is an env var so you can configure inside Docker,
  systemd, Claude Desktop / Cursor configs, or direnv with the same
  primitive.
- Secrets stay in env — never in the DB, never on disk.

Variables are grouped below by what they control.

## Core

### GNOSIS_MCP_BACKEND

auto | sqlite | postgres — default auto.

auto inspects GNOSIS_MCP_DATABASE_URL / DATABASE_URL: a postgresql://
URL selects Postgres, anything else (or unset) selects SQLite.

### GNOSIS_MCP_DATABASE_URL

Database connection string. Falls back to DATABASE_URL if unset.

- SQLite: sqlite:///absolute/path/to/docs.db (or leave unset for the default
  XDG-compliant path).
- Postgres: standard libpq URL, e.g. postgresql://user:pass@host:5432/db.

### GNOSIS_MCP_WRITABLE

true | false — default false.

Gate for the three write tools (upsert_doc, delete_doc, update_metadata).

When false, those three tools are withdrawn from tools/list — a
read-only client is never handed a tool it cannot call, and sees six tools
rather than nine, three of which could only ever fail. A call to one of them
then fails as an _unknown tool_, because as far as the server's advertised
surface is concerned it does not exist. No data is mutated either way.

The in-call check is unchanged: with writes enabled the tools are advertised,
and a call that is still refused for another reason (for example
update_metadata with no fields to update) reports MCP isError: true. Tool
failures carry their payload as the error text of a failed result, not as a
{"error": ...} body inside a _successful_ one.

This changed in v0.15.0. Before that, all nine tools were advertised
regardless and a refused write returned a {"error": ...} payload inside a
successful result — indistinguishable from data, and impossible for a client
to retry or gate on uniformly.

### GNOSIS_MCP_LOG_LEVEL

DEBUG | INFO | WARNING | ERROR | CRITICAL — default INFO.

## Transport

### GNOSIS_MCP_TRANSPORT

stdio | streamable-http | sse — default stdio.

Stdio is the MCP-client default; streamable-http exposes a /mcp endpoint
you can deploy publicly or on a network; sse is a legacy MCP transport.

### GNOSIS_MCP_HOST

Default 127.0.0.1. Bind address for the HTTP transports. Use 0.0.0.0
to accept connections from other hosts (and remember to put an auth layer
in front — see GNOSIS_MCP_API_KEY).

### GNOSIS_MCP_PORT

Default 8000. Port for the HTTP transport.

## GNOSIS_MCP_CHUNK_SIZE

Default 2000. Minimum 500. Unit: characters (not tokens, not
words).

Target character length for chunks. Chunks never split inside fenced code
blocks or markdown tables; splits prefer H2, then H3/H4, then paragraph
boundaries.

Rough conversion: 2000 chars ≈ 600 tokens ≈ 300-350 English words.

Why 2000. On a real 558-doc developer-docs corpus with 25 hand-written
golden queries, we swept chunk sizes 1000 → 4000 chars in steps. The peak
sits on an 1800-2000 char plateau (0.8702 nDCG@10); both smaller
(fragments sections, dilutes BM25 term density) and larger (merges
unrelated content, same dilution in the other direction) score worse.
2000 is chosen over 1800 as the high end of the plateau — same quality,
fewer chunks, faster ingest. Full sweep in
[bench-experiments-2026-04-18](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-bench-experiments-2026-04-18.md).

Raise it to 3000-4000 for long-form prose (blog posts, ADRs) where
sections are naturally bigger. Lower to 1000-1500 for API references
or rows-of-tables content where each fact is short and standalone.

## GNOSIS_MCP_MAX_DOC_BYTES

Default 50_000_000 (50 MB).

Maximum content size accepted by upsert_doc. Prevents accidentally
attempting to index a 2 GB SQL dump.

## GNOSIS_MCP_CONTENT_PREVIEW_CHARS

Default 200. Minimum 50.

Length of the preview slice returned by search_docs. Set larger if you want
chunks returned nearly whole; smaller if you're paying per-token downstream.
