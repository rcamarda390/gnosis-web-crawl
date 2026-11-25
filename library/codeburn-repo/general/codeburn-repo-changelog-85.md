---
title: "Changelog: Fixed (CLI)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (CLI)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-84.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-86.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (CLI).

## Fixed (CLI)

- Model names in reports. Models priced through a sibling alias no longer
  show their internal pricing key: ZCode/Hermes GLM-5.2 and Grok Build display
  their real names, gpt-5.5 labels as GPT-5.5, and gpt-5.3-codex-spark is
  distinguished from base GPT-5.3 Codex. (#548, #550, #539 thanks @ozymandiashh)
- Hermes lowercase glm-5.2 prices the same as GLM-5.2. (#545, thanks @ozymandiashh)
- Daily cache purges cached today/future entries on hydration and is bumped
  to v9 so newly supported providers backfill across history without a manual
  cache clear. (#550)
- Cursor scans the requested window instead of a blind 250k ROWID cap. (#482, #512)
- cursor-agent ingests the workspace-less CLI transcript layout. (#542, thanks @ozymandiashh)
- Claude Code project names no longer collapse to a parent folder, and stray
  .git directories no longer over-group projects. (#540, thanks @ozymandiashh)
- Copilot shell commands and skills/agents display correctly. (#527, thanks @jonjozwiak)
- Codex attributes MCP calls emitted as event_msg/mcp_tool_call_end. (#513)
- Antigravity reads the current agy CLI on-disk layout. (#541, thanks @ozymandiashh)
- Workflow/ultracode subagent usage is now counted. (#470)
- --provider is validated and the non-TTY report is deterministic. (#501)
- The dashboard plan banner is scoped to its own provider tab. (#524)
- Test isolation and environment-collision fixes. (#530, thanks @tvcsantos)

## Added (macOS menubar)

- Custom daily budget. Set a custom daily budget amount; the alert respects
  the display metric (Cost or Tokens). (#497, #505, #506)
- Agent tabs show every active agent for the selected range, ordered by
  usage. (#549)
- Polished status-item menu and About tab (Star and Sponsor links). (#509)

## Fixed (macOS menubar)

- Keychain prompts. Stop repeated keychain prompts on token refresh; read the
  Claude keychain via the security CLI on silent refresh. (#490, #491)
- Restore the right-click status-item menu on macOS 27. (#472, thanks @theparlor)
- Support installer HTTP proxies. (#475, thanks @sleicht)
- Surface the CLI's stdout/stderr on a decode failure so a stray banner is
  self-diagnosing. (#515, #547)
- Reduce repeated status parsing and guard against clock skew. (#486, thanks @vaibhavarora14; #499)
- The cost budget stays in USD and an empty custom budget is flagged. (#508)
- Drop the  tok suffix from the Total Tokens metric. (#511)

## Added (CLI)

- MCP server. codeburn mcp runs a stdio Model Context Protocol server
  exposing get_usage and get_savings to AI agents, with project names
  pseudonymized by default (opt-in reveal). (#429)
- New providers: Devin (#444), Antigravity IDE (#418), JetBrains —
  IntelliJ/DataGrip via Copilot (#433), coder/mux (#438), and an opt-in
  Vercel AI Gateway datasource via AI_GATEWAY_API_KEY (#432).
- Automatic pricing gap-fill from models.dev and OpenRouter for models
  LiteLLM has not indexed yet (e.g. Claude Fable 5). (#457)
- Proxy-aware cost attribution. codeburn proxy-path marks a project as
  routed through a subscription-backed proxy (e.g. Claude Code over GitHub
  Copilot); the full API-rate cost is reported as subscription-covered so the
  dashboard shows net out-of-pocket, leaving actual cost untouched. (#417, #459)
- Local-model cost savings reports. New codeburn model-savings command
  maps a local-model name (e.g. llama3.1:8b) to a paid baseline (e.g.
  gpt-4o) so the dashboard can report the counterfactual spend the same
  tokens would have incurred on the baseline. The local call still costs
  $0; the new savingsUSD field tracks the avoided spend separately from
  costUSD everywhere a number is shown (dashboard, JSON/CSV exports,
  menubar payload, macOS menubar, GNOME extension, daily cache rollups).
  Historical savings are recomputed automatically when the baseline
  mapping changes (config-hash invalidation on the daily cache). Daily
  cache schema bumped to v8. (#421)
- CNY currency support. (#430)
- Contribution heatmap insight. (#437)
