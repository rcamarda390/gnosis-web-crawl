---
title: "How CodeBurn reads your data: Per-tool data locations and parsing"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/how-it-works.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use How CodeBurn reads your data: Per-tool data locations and parsing."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-how-it-works.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-how-it-works-3.md
---

# How CodeBurn reads your data

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/how-it-works.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use How CodeBurn reads your data: Per-tool data locations and parsing.

## Per-tool data locations and parsing

| Provider | Data location | Notes |
|----------|---------------|-------|
| Claude Code | ~/.claude/projects/<sanitized-path>/<session-id>.jsonl | Each assistant entry carries model name, token usage (input, output, cache read, cache write), tool_use blocks, and timestamps. |
| Claude (multiple config dirs) | Set via CLAUDE_CONFIG_DIRS (e.g. ~/.claude-work:~/.claude-personal) | Scans every listed directory and merges sessions into one row per project so totals reflect all your Claude usage. Use : on POSIX, ; on Windows; overrides CLAUDE_CONFIG_DIR. Missing or unreadable directories are skipped. |
| Codex (OpenAI) | ~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl, ~/.codex/archived_sessions/rollout-*.jsonl | Reads token_count events (per-call and cumulative usage) and function_call entries for tool tracking; attributes cost by project working directory. codeburn report --provider codex views Codex alone. |
| Cursor | SQLite state.vscdb under globalStorage: macOS ~/Library/Application Support/Cursor/User/globalStorage/, Linux ~/.config/Cursor/User/globalStorage/, Windows %APPDATA%/Cursor/User/globalStorage/; results cached at ~/.cache/codeburn/cursor-results.v<n>.json | Input tokens come from Cursor's own per-conversation context meter (composerData.promptTokenBreakdown), credited once per conversation on a stable anchor; tool calls and shell commands are read from the agent stream (agentKv), and Composer house models are priced from Cursor's published rates. Output is a reply-text estimate and cache tokens are server-side only, so figures are marked estimated and undercount the Cursor admin console for long conversations. The cache auto-invalidates when the database changes; the first run on a large database can take a minute. |

## Per-tool data locations and parsing (cont. 1)

| Provider | Data location | Notes |
|----------|---------------|-------|
| OpenCode | SQLite ~/.local/share/opencode/opencode*.db or file-based ~/.local/share/opencode/storage/ (respects XDG_DATA_HOME; OPENCODE_DATA_DIR/OPENCODE_DB_PREFIX for renamed/forked builds) | Queries session, message, and part read-only and recalculates cost via LiteLLM (falling back to OpenCode's own cost field for unpriced models). Subtask sessions (parent_id IS NOT NULL) are excluded to avoid double counting; multiple channel databases are supported. |
| Gemini CLI | ~/.gemini/tmp/<project>/chats/session-*.json | One JSON file per session with real token counts (input, output, cached, thoughts) per message, so no estimation is needed. Input is reported inclusive of cached, so CodeBurn subtracts cached before pricing to avoid double charging. |
| Antigravity (CLI & IDE) | Session files under .gemini/ folders, plus the running language server | Pulls granular trajectory and pricing from the language server process. For the short-lived CLI, optionally install a status-line hook with codeburn antigravity-hook install so usage is captured between menubar refreshes. The IDE is detected via the --app-data-dir antigravity-ide flag on Windows. |
| GitHub Copilot | ~/.copilot/session-state/ (legacy CLI); VS Code/VSCodium workspaceStorage/* chat sessions, GitHub.copilot-chat/transcripts/, and the agent-traces.db OpenTelemetry store; JetBrains IDEs (IntelliJ, PyCharm, …) under ~/.config/github-copilot/<ide>/<kind>/<storeId>/copilot-*-nitrite.db | The OTel SQLite store is preferred when present (it carries real input/output/cache token counts). Other sources carry no explicit counts, so tokens are estimated from content length and the model is inferred from tool call ID prefixes. JetBrains sessions read from a Nitrite (H2 MVStore) .db; project comes from the plugin's projectName field (else the .git root of a referenced file). See [providers/copilot.md](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md). |
