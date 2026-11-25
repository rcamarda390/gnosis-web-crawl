---
title: "How CodeBurn reads your data: Per-tool data locations and parsing (cont. 2)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/how-it-works.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use How CodeBurn reads your data: Per-tool data locations and parsing (cont. 2)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-how-it-works.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-how-it-works-2.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-how-it-works-4.md
---

# How CodeBurn reads your data

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/how-it-works.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use How CodeBurn reads your data: Per-tool data locations and parsing (cont. 2).

## Per-tool data locations and parsing (cont. 2)

| Provider | Data location | Notes |
|----------|---------------|-------|
| Kiro | .chat JSON files | Token counts are estimated from content length. The model is not exposed, so sessions are labeled kiro-auto and costed at Sonnet rates. |
| Mistral Vibe | ~/.vibe/logs/session/ (or $VIBE_HOME/logs/session/); each folder has meta.json + messages.jsonl | Reads cumulative prompt/completion totals and model pricing from meta.json, then the first user prompt and tool calls from messages.jsonl. Emits one record per session (source data is cumulative, not per turn); subagent sessions under agents/ are counted separately. |
| OpenClaw | ~/.openclaw/agents/*.jsonl (legacy .clawdbot, .moltbot, .moldbot) | Token usage comes from assistant message usage blocks; the model from modelId or message.model. |
| OpenClaude | ~/.openclaude/projects/<slug>/*.jsonl (or $CODEBURN_OPENCLAUDE_DIR/projects/) | Claude Code fork routed to any LLM backend; transcripts are Claude-Code schema. Only usage-bearing assistant lines become calls; no cost field exists, so every call is priced from the shared tables and flagged estimated. Sidechain (subagent) lines are counted as real spend. |
| Warp | ~/Library/Group Containers/2BBY89MBSN.dev.warp/Library/Application Support/dev.warp.Warp-Stable/warp.sqlite (Preview fallback) | Reads agent_conversations, ai_queries, and blocks, emitting one call per finalized exchange. Exchange token share is estimated from prompt-size weighting normalized to conversation totals; run_command blocks attach to the nearest preceding exchange by timestamp. |
| Zed | SQLite ~/Library/Application Support/Zed/threads/threads.db (Linux ~/.local/share/zed/threads/) | One row per agent thread; the blob is zstd-compressed JSON with per-request token usage (input, output, cache read, cache write) and the thread's model. Threads are topped up to the exact cumulative counter so totals match the store. |

## Per-tool data locations and parsing (cont. 3)

| Provider | Data location | Notes |
|----------|---------------|-------|
| Forge | SQLite ~/.forge/.forge.db | Queries conversations read-only and parses context.messages. Assistant usage entries provide prompt, completion, and cached counts; CodeBurn subtracts cached from prompt for input pricing, emits one call per assistant message, and extracts tool calls plus shell commands. |
| Pi / OMP | ~/.pi/agent/sessions/<sanitized-cwd>/*.jsonl (Pi), ~/.omp/agent/sessions/<sanitized-cwd>/*.jsonl (OMP) | Each assistant message carries usage (input, output, cacheRead, cacheWrite) plus inline toolCall blocks. Tool names normalize to the standard set (bash → Bash, dispatch_agent → Agent); bash commands come from toolCall.arguments.command. |
| Codebuff (formerly Manicode) | ~/.config/manicode/projects/<project>/chats/<chatId>/chat-messages.json (honors CODEBUFF_DATA_DIR; walks manicode-dev / manicode-staging) | Bills in credits, so each completed assistant message is costed at the public rate of $0.01/credit via msg.credits. When an upstream provider's stashed RunState records token-level usage (message.metadata.runState.sessionState.mainAgentState.messageHistory[*].providerOptions), the real tokens and LiteLLM cost take precedence. Native tool names (read_files, str_replace, run_terminal_command, spawn_agents) normalize to Read, Edit, Bash, Agent. |
| Cline / KiloCode | VS Code globalStorage across VS Code, VS Code Insiders, and VSCodium (Cline at saoudrizwan.claude-dev, plus ~/.cline/data) | Cline-family agents. CodeBurn reads ui_messages.json from each task directory, extracting token counts from type: "say" entries with say: "api_req_started". |
