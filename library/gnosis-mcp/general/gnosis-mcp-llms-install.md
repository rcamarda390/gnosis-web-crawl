---
title: "Gnosis MCP — Installation Guide"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/llms-install.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Gnosis MCP — Installation Guide."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-llms-install-2.md
---

# Gnosis MCP — Installation Guide

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/llms-install.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Gnosis MCP — Installation Guide.

Three install paths, pick the one that matches how you work:

| You want… | Path | Effort |
|---|---|---|
| Plugin for Claude Code — agents, skills, hooks, and the MCP server auto-wired | Path A (plugin marketplace) | One command |
| Manual control — cherry-pick which agents/skills land in your config, edit them first | Path B (copy-paste) | ~5 minutes |
| Just the MCP server — you don't use Claude Code or don't want the plugin extras | Path C (MCP-only) | Per-editor JSON snippet |

All three paths install the same underlying gnosis-mcp Python package. The difference is what wires up around it.

## Agent checklist

*For an AI agent installing gnosis-mcp on a user's behalf.* Work these in order — each step says how
to verify it and what to do when it fails. The prose below is the same procedure written for humans;
Path C is the closest match.

1. Confirm the target. Ask which folder of docs to index, and whether the user wants the Claude
   Code extras (Path A or
   Path B) or only the MCP server
   (Path C). Don't guess the docs path.
2. Install. Python 3.11 or later (python --version).

   ```bash
   pip install 'gnosis-mcp[embeddings,web]'
   # or, when the machine has no suitable Python:
   uv tool install 'gnosis-mcp[embeddings,web]'
   ```

   *Verify:* gnosis-mcp --version prints a version. *If it fails:* no Python 3.11+ — install
   [uv](https://docs.astral.sh/uv/) and use the uv tool install form; on Windows see
   Platforms for the .exe path.
3. Check that SQLite has FTS5 — before ingesting. Keyword search needs SQLite FTS5, which is
   compiled into the Python build rather than guaranteed by it. Run this with the same Python that
   runs gnosis-mcp:

   ```bash
   python -c "import sqlite3; sqlite3.connect(':memory:').execute('CREATE VIRTUAL TABLE t USING fts5(x)')"
   ```

## Agent checklist (cont. 1)

   Exit 0 = FTS5 is present. no such module: fts5 = it is not — stop and tell the user, because
   every later step would appear to succeed while search returns nothing. Fix the Python (python.org
   installer, uv python install) or use PostgreSQL instead.
4. Initialise the database. gnosis-mcp init-db (idempotent). *Verify:* gnosis-mcp check
   prints FTS5: ready and ends with Result: healthy (exit 0) — the exit code is the gate. A
   non-zero exit here is a stop condition, not a warning.
5. Ingest. gnosis-mcp ingest <path> --dry-run to preview, then
   gnosis-mcp ingest <path> --embed. *Verify:* gnosis-mcp stats reports a non-zero
   Documents / Chunks count.
6. Prove retrieval works. gnosis-mcp search "<a phrase you know is in the docs>" must return
   hits. If it returns nothing, the user's agent will find nothing either — fix that before wiring a
   client.
7. Wire the client. Run gnosis-mcp setup to see what it wants to write, then
   gnosis-mcp setup --write to apply it. This is not a convenience wrapper — it is the only
   path that resolves the server command *for this machine*, which is the step every
   hand-copied snippet gets wrong. --client <name> limits it to one client, --json gives you
   a machine-readable report. See Wire the client for the full surface and
   for the clients whose config is not a JSON map (Platforms covers Windows).
8. Prove it gets used. Run gnosis-mcp doctor. A config file only expresses intent; the
   doctor reads the access log and tells you whether a client has *actually called* the server.
   "Wired but no call has ever been logged" is the failure this catches, and it is invisible
   everywhere else — no error, no log line, no results.
9. Report. Docs path, database path, backend, doc/chunk counts, the client config file you
   wrote, and anything you skipped. If a step failed, report the failure instead of continuing or
   claiming success.

## Agent checklist (cont. 2)

Failures at any step: [docs/troubleshooting.md](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-troubleshooting.md). Never report "setup
complete" without the check, search and doctor output to back it.
