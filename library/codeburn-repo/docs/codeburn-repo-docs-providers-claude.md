---
title: "Claude"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/claude.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Claude."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-claude-2.md
---

# Claude

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/claude.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Claude.

Anthropic Claude Code CLI and Claude Desktop's local agent mode.

- Source: src/providers/claude.ts
- Loading: eager (src/providers/index.ts:1)
- Test: tests/providers/claude-cowork-ledger.test.ts and tests/providers/claude-cowork-ledger-readonly.test.ts, plus tests/parser-claude-cwd.test.ts, tests/parser-filter.test.ts, and tests/parser-mcp-inventory.test.ts.

## Where it reads from

| Source | Path |
|---|---|
| Claude Code CLI | $CLAUDE_CONFIG_DIR if set, otherwise ~/.claude/projects/ |
| Claude Desktop (macOS, classic) | ~/Library/Application Support/Claude/local-agent-mode-sessions/ |
| Claude Desktop (macOS, 3p/Cowork) | ~/Library/Application Support/Claude-3p/local-agent-mode-sessions/ |
| Claude Desktop (Windows, classic) | %APPDATA%/Claude/local-agent-mode-sessions/ |
| Claude Desktop (Windows, MSIX) | %LOCALAPPDATA%/Packages/<Claude package>/LocalCache/Roaming/Claude/local-agent-mode-sessions/ |
| Claude Desktop (Linux) | ~/.config/Claude/local-agent-mode-sessions/ |

From October 6, 2026, new Claude Cowork tasks on Pro and Max plans run in Anthropic's cloud instead of on your computer, so they no longer write local session files and CodeBurn can't price them. Tasks started on your computer before then are still read. Plan limits are unaffected: the Claude quota windows come from Anthropic's own usage figures, which include cloud Cowork. Claude Code runs locally and is tracked as before.

For Desktop, findDesktopProjectDirs walks up to 8 levels deep looking for projects/ subdirectories, skipping node_modules and .git.

Desktop session roots are resolved in this order:

1. A non-empty CODEBURN_DESKTOP_SESSIONS_DIR overrides discovery and is the
   only returned root.
2. macOS checks both the classic Claude path and the Claude-3p Cowork path.
3. Windows always includes the classic path first. It then scans
   %LOCALAPPDATA%/Packages for package directories whose names start with
   Claude_ or contain .Claude_, sorted by package name, and includes only
   packages whose full MSIX sessions path exists as a directory.
4. Other platforms use the single Linux path shown above.

All returned roots are absolute, resolved, and deduplicated. Missing or
unreadable Windows package directories are ignored.

## Storage format

JSONL, one event per line, per session file. Sessions live under <project>/<sessionId>.jsonl.
Claude Desktop 3p also writes usage-ledger/*.ndjson records under its
local-agent-mode-sessions root. Both surface: "cowork" and
surface: "code" records are included and labeled Claude Cowork and
Claude Code, respectively.

A ledger record and a JSONL transcript can describe the same API call. The
transcript call is kept, since it carries the project, tools, and turn
classification, and a ledger call is dropped only when its model, token
counts, and timestamp match a transcript call within 30 seconds. This keeps
the request counted once while retaining it when the transcript is later
deleted.

## Parser

src/parser.ts reads Claude JSONL files directly with full turn grouping,
dedup of streaming message IDs, and MCP tool inventory extraction.
createSessionParser reads the Desktop usage ledger, which is parsed through
the shared provider cache so its records can be served independently of the
transcript tree.

Claude Code can record a message sent while it is working as an
attachment entry with attachment.type: "queued_command" and
commandMode: "prompt". CodeBurn counts a timestamped, non-empty prompt as a
new user turn and assigns later assistant API calls to it. Task notifications,
IDE or system-reminder injections, slash commands, and other attachment types
are ignored, as are peer and agent-message queued commands
(isMeta: true/origin.kind: "peer"), which are queue plumbing rather than a
prompt the user typed. Turns represent API usage, so a queued prompt with no following
assistant API call is omitted, just like an ordinary user message with no
assistant call.
