---
title: "Changelog: Added"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: Added."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-6.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-8.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added.

## Added

- The MCP instructions field. initialize now carries the standard
  instructions guidance describing when to reach for each tool. Until now the
  server's only prose description of itself lived in a client-specific
  serverInstructions key in .mcp.json, which most MCP clients ignore
  entirely — a tools-only client got terse docstrings and nothing else.
- Per-client access-log attribution. search_access_log records the calling
  client's clientInfo (name and version) from the MCP handshake, so a database
  shared by two clients no longer conflates their traffic irrecoverably — the
  column can be queried per client. (Surfacing that in the savings and stats
  output is a follow-up; those still aggregate by tool today.)
  Existing SQLite databases migrate themselves on the
  next start. PostgreSQL keeps working unchanged but does not self-migrate —
  that backend has no post-release column mechanism at all, so an existing PG
  schema needs ALTER TABLE <schema>.search_access_log ADD COLUMN client text;
  once. Until then the column is feature-detected and simply omitted from the
  insert, exactly as the token columns already are.
- serve --search-limit-max and serve --content-preview-chars mirror the
  GNOSIS_MCP_SEARCH_LIMIT_MAX / GNOSIS_MCP_CONTENT_PREVIEW_CHARS environment
  variables, so verbosity is adjustable per invocation.

## Changed

- Write tools are no longer advertised when writes are disabled.
  upsert_doc, delete_doc and update_metadata are withdrawn from
  tools/list unless GNOSIS_MCP_WRITABLE=true, so a read-only client sees six
  useful tools instead of nine, three of which could only ever return an error.
  The in-call cfg.writable gate is unchanged, so no call becomes possible that
  was not possible before.
- Tool failures now report MCP isError: true. They previously returned a
  {"error": ...} body inside a _successful_ result, which meant a failed call
  was indistinguishable from data and no client could retry, render, or gate on
  it uniformly. The JSON payload text is unchanged.

## Fixed

- serverInfo.version reported the mcp SDK's version. Clients were told
  1.27.0 — the SDK pin — instead of gnosis-mcp's own version, because FastMCP
  never forwards a version to the low-level server, which then falls back to its
  own. Anything version-gating on the handshake was reading a lie.
- A cold start no longer fails every call. serve against a database that had
  never been initialised advertised every tool and then failed each call with
  no such table documentation_chunks_fts. Only init-db, ingest and eval
  ever created the schema, so the documented install order (ingest before serve)
  hid a first run that was broken for anyone who wired the server up first —
  which is exactly what a new MCP client does.
- gnosis-mcp check always exited 0, including against an uninitialized or
  unreachable database, so it could not gate a setup script, installer, or CI.
  It now exits 1 when the schema is incomplete and names the missing pieces.
- The no such table hint pointed at check, which only diagnoses; it now names
  init-db and ingest.

## Security

## [0.14.1] - 2026-08-20

For PyPI users this is the first release since 0.13.3 that actually shipped:
the v0.14.0 publish run failed its version-parity gate (see Fixed below), so
0.14.1 is the release that delivers the v0.14.0 features (POST /v1/embed)
to PyPI, plus the security hardening and a dependency refresh.

## Changed

- Dependency refresh — uv.lock upgraded across the board (starlette
  1.0 → 1.6, uvicorn 0.44 → 0.52, sse-starlette 3.3 → 3.4, tokenizers
  0.22 → 0.23, trafilatura 2.0 → 2.2, among others). All 687 tests pass on
  the new set.
- Dev tooling: pinned ruff>=0.14,<0.16. ruff 0.16 introduces ~90 new
  findings (largely BLE001 blind-except hits in deliberate log-and-continue
  paths); adopting it deserves a dedicated pass, not a drive-by inside a
  dependency bump.
