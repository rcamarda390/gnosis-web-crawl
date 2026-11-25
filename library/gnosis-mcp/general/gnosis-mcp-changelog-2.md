---
title: "Changelog: [0.17.1] - 2026-09-11"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: [0.17.1] - 2026-09-11."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-3.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: [0.17.1] - 2026-09-11.

## [0.17.1] - 2026-09-11

A one-bug patch. get_context had been failing on Postgres for every caller
since 0.10.11, and nothing said so: the tool returned an error with no hint at
the cause, the REST endpoint answered 500, and the CLI's own access-log purge
failed the same way.

### Fixed

- get_context (MCP tool and GET /api/context), and the access-log purge in
  gnosis-mcp cleanup, raised DataError on Postgres. get_top_accessed and
  purge_access_log bound days as an int into ($1 || ' days')::interval;
  Postgres infers $1 as text when it parses the statement, so asyncpg
  rejected the int at bind time. Both now bind str(days) — the same pattern
  savings_report and client_usage already use in the same file. SQLite
  interpolates the cutoff as a literal and never had the bug.

## [0.17.0] - 2026-09-10

Installing gnosis-mcp was never the hard part. Wiring it up was, and nobody
noticed how badly, because every failure in that half is silent: a client
pointed at a path that does not exist on your machine starts fine and registers
zero tools, and a perfectly wired client whose agent never reaches for it
returns nothing, logs nothing, and errors nowhere. This release makes the wiring
reproducible and gives you a way to see whether it worked.

## Added

- gnosis-mcp setup — one command, ten clients, no paths to edit. It
  resolves the server command for the machine it is running on instead of the
  one a README assumed, and writes each client's entry inside a marker-delimited
  managed block, so re-running after an upgrade rewrites one region in place
  rather than appending a duplicate. Text outside the markers is never read,
  reordered, or reformatted. Prints by default; nothing is written without
  --write.

  gnosis-mcp is rarely where a snippet expects it — uv tool install leaves a
  symlink in ~/.local/bin, a venv install is reachable only through its own
  bin, and an MCP client spawns servers from a different working directory and
  a different PATH than your shell. setup writes the stable absolute path,
  and deliberately does not follow a console-script symlink into the package
  manager's private directory.

  Clients are a registry, not a chain of special cases: Claude Code, DeepSeek
  Harness, OpenAI Codex CLI, Gemini CLI, Cursor, VS Code, Windsurf, Cline, Zed,
  and a printed entry for anything else. Where a client ships its own mcp add
  command, that command is used and the config file is left to the vendor; if it
  exists but fails, setup reports the failure instead of quietly writing a
  second config the vendor's tooling would disagree with (--no-cli forces
  direct edits).
