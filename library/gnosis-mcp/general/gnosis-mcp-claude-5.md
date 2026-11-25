---
title: "Gnosis MCP -- MCP Documentation Server: Rules"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CLAUDE.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Gnosis MCP -- MCP Documentation Server: Rules."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-claude.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-claude-4.md
---

# Gnosis MCP -- MCP Documentation Server

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CLAUDE.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Gnosis MCP -- MCP Documentation Server: Rules.

## Rules

- No pydantic, no click, no ORM
- All SQL identifiers must be validated
- Pure functions should be unit-testable without a database
- Write tools must always check cfg.writable first
- Backend implementations use natural SQL in their own dialect — no leaky abstraction
