---
title: "Copilot: VS Code agent host (Copilot CLI engine) (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Copilot: VS Code agent host (Copilot CLI engine) (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-2.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-4.md
---

# Copilot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Copilot: VS Code agent host (Copilot CLI engine) (cont. 1).

## VS Code agent host (Copilot CLI engine) (cont. 1)

- No per-turn tokens. assistant.message has no outputTokens, and
  assistant.turn_start / turn_end carry only ids. Each assistant.message
  is one model request and counts as one call with zero tokens (apiCallId
  is per request; 10 messages = requests.count 10 on the real session).
- Exact after the session ends. The session.shutdown rollup is the only
  token record. When no assistant.message in a leg carried outputTokens, the
  rollup call carries that leg's output as well as input and cache. It also
  carries modelMetrics[model].totalNanoAiu (per-leg delta) as nanoAiu, which
  makes the session's Copilot credits exact. totalNanoAiu is a running bill
  that does not reset at compaction, so its delta has its own sentinel.
  Resumed and compacted sessions are covered by a synthetic test only; no real
  one was available.
  On the real test session (gpt-5-mini) the token cost at list rates matched
  totalNanoAiu to the last digit.
- Live sessions. Token counts and credits for VS Code Copilot sessions appear
  when the session ends. Until then the requests show as calls with no tokens
  and $0. session.usage_checkpoint events carry a running totalNanoAiu but
  no tokens; they are not read, so credits come from one place only.
- With session-store rows (CLI 1.0.8x), the rows replace the rollup and
  carry each request's own output, input, cache and total_nano_aiu, so the
  session is exact request by request, compactions included, and the leg's
  residual comes out at zero.
- ACP sessions often never shut down. JetBrains AI Chat (and any other ACP
  host) runs copilot --acp, and quitting the IDE kills the process, so
  events.jsonl ends without a session.shutdown. Its store rows still make
  the session exact: tokens, cost and credits come from the rows. Measured on
  a real PyCharm session (CLI 1.0.85, gpt-5.6-terra and kimi-k3, 9 requests,
  no shutdown): cost equals GitHub's total_nano_aiu to the digit.
- Not read. VS Code's agentSessionData/*/session.db,

## VS Code agent host (Copilot CLI engine) (cont. 2)

  globalStorage/agent-host.db and globalStorage/github.copilot-chat/session-store.db.
  session.db turn_usage does hold per-interaction totals
  (_meta.turnTokenTotals, _meta.copilotUsage.totalNanoAiu) while the session
  is open, a possible future live source; its top-level token fields describe
  only the interaction's last request.

## OpenTelemetry (OTel) source

When VS Code Copilot Chat's agent-traces.db exists, the parser reads per-LLM-call token
breakdowns (input, output, cache-read, cache-creation) from it, which the JSONL sources do
not record. Discovery is skipped with CODEBURN_COPILOT_DISABLE_OTEL=1, and the DB path
can be overridden with CODEBURN_COPILOT_OTEL_DB.

If OTel discovery finds at least one source, workspace chatSessions/*.jsonl and
emptyWindowChatSessions/*.jsonl are skipped. Those journals can mirror the same Copilot
turns under IDs that do not match OTel turn IDs, so CodeBurn prefers the richer OTel data
instead of trying to dedupe across stores.

- Requires Node 22+. The OTel source uses the built-in node:sqlite module (the same
  backend as Cursor / OpenCode). On Node 20, or if the DB is missing / locked / corrupt /
  wrong-schema, OTel is skipped and the JSONL/transcript sources are used as a fallback.
- Durable cache (monotonic totals). Copilot is marked durableSources: OTel-derived
  cache entries are never evicted when VS Code prunes old spans from the DB, so
  month-to-date totals do not drop as the DB rotates. Orphaned entries age out after
  90 days; sources still present in discovery remain cached regardless of call age.
- Upgrade note. The first run after upgrading to the OTel version bumps the copilot
  parse version, which discards the prior copilot cache. Spans already pruned from the DB
  before the upgrade cannot be recovered, so monotonicity starts from the upgrade point,
  not retroactively.
