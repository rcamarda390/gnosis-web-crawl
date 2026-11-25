---
title: "Codex: Quirks"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/codex.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Codex: Quirks."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codex.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codex-2.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codex-4.md
---

# Codex

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/codex.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Codex: Quirks.

## Quirks

- Newer Codex builds emit one token_usage_record per model response with a response_id. Those records are the preferred usage source from the first usable record onward; earlier token_count events in a mixed rollout still count, and malformed records leave the legacy fallback active.
- Older rollouts use token_count: last_token_usage is used directly; cumulative-only events compute deltas against the prior turn; events with neither usage field estimate from message text length (CHARS_PER_TOKEN = 4).
- Sessions can open with a token_count event carrying info: null (the rate-limit ping); these take the char-count estimate path, not the dedup path, unless a newer usage record has already switched the source.
- prevCumulativeTotal is initialized to null, not 0. A session whose first event reports total = 0 would otherwise be dropped as a "duplicate" of the initial state. prevInfoIdentity (the byte-identity string) is persisted in the resume state alongside it.
- prev* token counters are advanced on every counted token_count event, including ones that used last_token_usage. Earlier code only updated them on the fallback branch, which double-counted any session that mixed modes.
- OpenAI counts cached tokens inside input_tokens. The parser subtracts them so the rest of the codebase can assume Anthropic semantics (cached are separate).

## Live quota (ChatGPT subscription)

Separate from the log parser above: the desktop app and the macOS menubar read
live quota from GET https://chatgpt.com/backend-api/wham/usage using the Codex
OAuth token. Two independent implementations of the same decoder, which must be
kept in sync:

- app/electron/quota/codex.ts: decodeCodexUsage() is the pure, exported decoder.
- mac/Sources/CodeBurnMenubar/Data/CodexSubscriptionService.swift: decodeUsage().

## Seat-based plans (Plus, Pro, Team)

rate_limit.primary_window / secondary_window carry used_percent,
reset_at and limit_window_seconds. The window *label* is inferred from the
duration (5-hour, Weekly, …), never from the plan, because window size is dynamic per
account. additional_rate_limits[] holds per-model limits (Codex Spark, etc.)
and is only surfaced when utilization is non-zero.

## Credit-metered plans (Business, Edu, Enterprise on flexible pricing)

These workspaces have no rate-limit windows: rate_limit comes back
null. Usage scales with credits, and an admin sets a monthly per-user credit
allowance. That allowance is the account's only limit and lives in
spend_control:

```jsonc
"spend_control": {
  "reached": false,
  "individual_limit": {
    "source": "workspace_spend_controls",
    "limit": "10000",              // string
    "used": "3028.9909675121307",  // string
    "used_percent": 30,            // number
    "remaining_percent": 70,
    "reset_after_seconds": 441896, // time *remaining*, not window length
    "reset_at": 1785542400
  }
}
```

Notes that have bitten us:
