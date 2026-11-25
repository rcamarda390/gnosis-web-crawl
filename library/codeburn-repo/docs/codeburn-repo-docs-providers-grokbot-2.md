---
title: "Grok Bot: Pricing"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/grokbot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Grok Bot: Pricing."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-grokbot.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-grokbot-3.md
---

# Grok Bot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/grokbot.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Grok Bot: Pricing.

## Pricing

grokbot-auto is aliased to grok-4.6 in src/models.ts, xAI's published rate of $2.00 / M input, $6.00 / M output and $0.50 / M cached input. The app serves opaque Cursor sand-* model aliases (sand-78zum5, sand-cua, …) and records none of them locally, so there is no honest per-model attribution to make; pricing it at xAI's current flagship rate, with the cost flagged estimated, is the closest truthful reading.

## Deduplication

Per grokbot:<agentId>:<requestId>.

## Quota

codeburn quota, the desktop app's Plans screen (app/electron/quota/grokbot.ts, a port of the reader below; the row is omitted when the app is not installed) and the macOS menubar's Grok Bot row (mac/.../GrokBotSubscriptionService.swift) all report Grok Bot's weekly allowance — the same "Weekly usage NN%, resets in N days" the app's own account menu shows, read from the call the app itself makes:

- POST https://api2.cursor.sh/aiserver.v1.DashboardService/GetSandUsageStatus, Connect-RPC, empty JSON body, Authorization: Bearer <cursor token>. Response: usagePercent (0..100), currentPeriodStart, nextResetTimestampUtc (exactly seven days apart), hasNonZeroIncludedLimit, usesPooledEnterpriseAllowance, hasAvailableUsage, upgradeRecommendation, and grokPlanLabel on newer builds. Emitted as one window labelled Weekly usage.
- GetCurrentPeriodUsage on the same service returns spendLimitUsage { individualUsed, individualLimit } in cents, the "Change limit" surface. Not read: it is a spend cap, not a capacity window.

No app, no row. All three readers first check that the app is on the machine — /Applications/Grok Bot.app, ~/Applications/Grok Bot.app, or the ~/.grokbot data root — and leave the provider out entirely when it is absent. The reading would otherwise still succeed and report whichever account Cursor is signed into, under a Grok Bot label. An account that is signed in but has no per-account reading (a pooled enterprise allowance, or no included allowance) is reported as a terminal state carrying that sentence, not as "not connected".

## Quota (cont. 1)

The credential is the Cursor IDE's, not Grok Bot's. Grok Bot keeps its own copy of the Cursor session in sand-secrets.json as an Electron safeStorage blob (base64 of v10 plus AES-128-CBC ciphertext, key in the macOS keychain), and CodeBurn does not decrypt an app's safe storage — the rule stated for "Codex Safe Storage" at src/quota/codex.ts:109. The Cursor IDE stores the same kind of token unencrypted in its VS Code state database under cursorAuth/accessToken, so src/quota/grokbot.ts reuses src/quota/cursor.ts's read-only lookup of that row rather than duplicating it.

The consequence is a real precondition, not a detail: this reading is Grok Bot's only when the Cursor app is signed into the account Grok Bot uses. With Cursor signed out, the provider reports "not signed in", the same state src/quota/cursor.ts reports. With Cursor signed into a different account, the percentage is that other account's. Nothing local can verify the two match. src/quota/cursor.ts is not a substitute either: it reads cursor.com/api/usage-summary and reports that dashboard's monthly window, a different allowance on the same vendor's dashboard.

Quota is the only usage number that exists. The bots run on xAI's cloud VM; the prompts, the model and the token counts never leave it, so no per-request usage is obtainable by any method — not by reading disk, not by any endpoint. The weekly percentage is a capacity reading, not accounting, and it cannot be reconciled against the estimated token totals above.

## Live sessions

Not wired up yet. The signals are there: sand-session-marker.json (pid, appVersion, startedAtMs, aliveAtMs, crashSeen) in the userData directory, ~/.grokbot/local-exec-daemon.json (pid, inflightCount), ~/.grokbot/host.lock, and the roster row's awaitingUserResponse / lastActivityAt.
