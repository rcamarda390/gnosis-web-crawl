---
title: "How CodeBurn reads your data: Per-tool data locations and parsing (cont. 4)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/how-it-works.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use How CodeBurn reads your data: Per-tool data locations and parsing (cont. 4)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-how-it-works.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-how-it-works-3.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-how-it-works-5.md
---

# How CodeBurn reads your data

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/how-it-works.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use How CodeBurn reads your data: Per-tool data locations and parsing (cont. 4).

## Per-tool data locations and parsing (cont. 4)

| Provider | Data location | Notes |
|----------|---------------|-------|
| Cline CLI | ~/.cline/data/sessions/<session-id>/ (honors CLINE_SESSION_DATA_DIR, CLINE_DATA_DIR, CLINE_DIR) | The Cline command-line agent, whose layout is unrelated to the VS Code extension's. Reads <session-id>.json for session metadata and the rolled-up usage, and <session-id>.messages.json for the per-message metrics block (input, output, cacheRead, cacheWrite, cost) that becomes one call each. |
| CodeWhale | ~/.codewhale/sessions/*.json plus unmigrated legacy ~/.deepseek/sessions/*.json; $CODEWHALE_HOME/sessions is an exact override | Emits one cumulative record per saved session. CodeWhale exposes only total_tokens, so CodeBurn preserves that aggregate in the input column rather than inventing an input/output split. Cost is the exact stored parent-session plus subagent USD total; model pricing is used only when the cost snapshot is absent. Tool blocks, shell commands, skills, and subagent types are retained. |
| DeepSeek Harness (dsh) | ~/.dsh/sessions/--<slug>--/<session-id>/session.jsonl.zstd (or session.jsonl when compression is off); DSH_HOME relocates the root | DeepSeek's open-source agent harness, unrelated to the CodeWhale desktop app. The .zstd log is a concatenation of independent zstd frames (one per write batch), decoded frame by frame. One call per (turn, step), with usage from the step's assistant/message (the streamed assistant/chunk sample is a draft of the same call, never a second one). DSH records tokens but no cost, so calls are priced from the shared tables with reasoning billed at the output rate. |
| IBM Bob | User/globalStorage/ibm.bob-code/tasks/<task-id>/ (GA IBM Bob and preview Bob-IDE app folders) | Reads ui_messages.json for API request token/cost records and api_conversation_history.json for the selected model. |

## Per-tool data locations and parsing (cont. 5)

| Provider | Data location | Notes |
|----------|---------------|-------|
| Kimi Code CLI | $KIMI_SHARE_DIR/sessions/<workdir-hash>/<session-id>/ or ~/.kimi/sessions/<workdir-hash>/<session-id>/ | Reads wire.jsonl StatusUpdate.token_usage records, mapping input_other, input_cache_read, input_cache_creation, and output into the standard token columns; includes subagents under each session's subagents/ folder. |
| LingTai TUI | ~/.lingtai/<agent>/logs/token_ledger.jsonl plus project homes from ~/.lingtai-tui/registry.jsonl (<project>/.lingtai/<agent>/logs/token_ledger.jsonl); honors LINGTAI_HOME / LINGTAI_TUI_HOME | Reads LingTai's append-only token ledger, mapping input - cached to fresh input, cached to cache reads, output to output, and thinking to reasoning. Nested daemon ledgers are skipped because parent ledgers already mirror daemon usage with source/run_id tags. |
| Vercel AI Gateway | [Vercel AI Gateway reporting API](https://vercel.com/docs/ai-gateway/capabilities/custom-reporting) (cloud, not local logs) | Set AI_GATEWAY_API_KEY or VERCEL_OIDC_TOKEN (from vercel env pull / vercel dev); requires a Vercel plan with Custom Reporting. Without credentials, it's skipped silently in the combined dashboard. Rows are daily aggregates per model with no request identity, so they may duplicate spend the local tools you pointed at the gateway already report — gateway spend is shown as its own row but excluded from totals by default. Include it with codeburn gateway-totals include. |

CodeBurn deduplicates messages (by API message ID for Claude, by cumulative token cross-check for Codex, by conversation/timestamp for Cursor, by session ID for Gemini, by session+message ID for OpenCode, by responseId for Pi/OMP, by chat folder + message ID for Codebuff, by session+message ID for Kimi), filters by date range per entry, and classifies each turn.
