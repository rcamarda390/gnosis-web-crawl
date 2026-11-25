---
title: "Copilot"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Copilot."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-2.md
---

# Copilot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Copilot.

GitHub Copilot Chat (CLI, VS Code core chat sessions, VS Code extension transcripts, and JetBrains IDE sessions).

- Source: src/providers/copilot.ts
- Loading: eager (src/providers/index.ts:3)
- Test: tests/providers/copilot.test.ts

## Where it reads from

Three JSONL locations plus two optional SQLite sources (see the OTel and session-store
sections). OTel is preferred when present; chatSessions are only discovered when no OTel
source is found. Other discovered sources are walked on every run; results merge and
dedupe.

VS Code, VS Code Insiders and VSCodium storage roots honor APPDATA on Windows and XDG_CONFIG_HOME on Linux. Unset or empty values fall back to AppData/Roaming under the home directory and ~/.config, respectively; macOS keeps ~/Library/Application Support. Workspace journals, global journals and OTel databases share these platform defaults. CODEBURN_COPILOT_WS_STORAGE_DIR and CODEBURN_COPILOT_GLOBAL_STORAGE_DIR override journal locations; CODEBURN_COPILOT_OTEL_DB selects the OTel database directly. New roots are discovered without invalidating Copilot's durable cached history from the previous location.

## Where it reads from (cont. 1)

1. Legacy CLI sessions: ~/.copilot/session-state/
2. VS Code core chat sessions: ~/Library/Application Support/Code/User/workspaceStorage/<hash>/chatSessions/*.jsonl plus ~/Library/Application Support/Code/User/globalStorage/emptyWindowChatSessions/*.jsonl and equivalents on Windows / Linux. Sessions saved by VS Code before 1.109 (February 2026) sit beside them as flat *.json files; VS Code keeps the flat file when it migrates a session to the journal, so both formats of one session dedupe on the same copilot-chatsession: key.
3. VS Code transcripts: ~/Library/Application Support/Code/User/workspaceStorage/<hash>/GitHub.copilot-chat/transcripts/ and equivalents on Windows / Linux
4. OTel SQLite store: VS Code Copilot Chat's agent-traces.db (see the OTel section). Preferred when present because it carries full input / output / cache token counts; legacy JSONL sources only record output tokens.
5. CLI session store: ~/.copilot/session-store.db (see the session-store section). One assistant_usage_events row per API request — the authoritative input/cache source for CLI and GitHub desktop-app sessions.
6. JetBrains IDE sessions: ~/.config/github-copilot/<ide>/<kind>/<storeId>/copilot-*-nitrite.db (see the JetBrains section). Covers IntelliJ IDEA, PyCharm, RubyMine, etc.

Microsoft 365 Copilot (Office, Teams) and Copilot in the browser are not supported: they leave no local usage data.

## Storage format

JSONL in the first three locations (schemas differ; the parser switches by source type / event shape), a SQLite DB for the OTel source, and a Nitrite (H2 MVStore) .db for the JetBrains source. VS Code core chat sessions use a delta journal: kind:0 sets the root object, kind:1 writes a value at path k, and kind:2 appends items to an array path.

An agent-mode request makes one model call per tool round. In Copilot Chat 0.69 (VS Code 1.141) result.metadata.promptTokens and outputTokens describe only the last of those calls, while the request itself carries the whole request: completionTokens (output summed over every call), modelTotals (per model inputTokens, cachedTokens, outputTokens, summed over every call) and copilotCredits (GitHub's billed total_nano_aiu / 1e9, subagents included). Core chat sessions, journal and legacy JSON alike, read each request in this order:

1. modelTotals, summed over its models: output, cache reads from cachedTokens, and input without the cached part (the Copilot engine counts cached tokens inside inputTokens; an input below the cached count is taken as already uncached).
2. Otherwise output from the request's completionTokens, then result.metadata.outputTokens; input from result.metadata.promptTokens, then the request's promptTokens. Both prompt fields hold the last call only, and there is no cache split, so input of a multi-round request without modelTotals stays undercounted.
