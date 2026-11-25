---
title: "Changelog: Fixed"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-44.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-46.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed.

## Fixed

- Hermes sessions on a flat subscription stop reporting $0.00, and provider totals stop leaking stale or false-zero figures into the menubar. Hermes writes estimated_cost_usd = 0.0 rather than NULL when its cost_status is unknown or included, and any non-null estimate was treated as a recorded amount, so the placeholder zero beat the token-based calculation forever; only a positive recorded estimate is trusted now, a zero falls through to the calculation, and a non-null actual_cost_usd still wins including an explicit $0. Around that, providerDetails.hasUsage becomes authoritative and fails closed for legacy payloads, provider history and cache are scoped to active provider periods so a stale provider cannot contribute a false zero, Hermes measured and estimated provenance is preserved through a version 3 session ledger with migration handling, provider paging arrows stay navigational, and versioned Claude family labels are derived so an observed id such as claude-fable-5-1 displays as Fable 5.1 without a hand-maintained entry. The refresh path snapshots its cache keys atomically and joins an all-provider refresh already in flight instead of launching competing work, and reconciles cost and call mismatches independently rather than accepting a partially stale payload. DAILY_CACHE_VERSION moves to 31, so settled days re-derive once on the first run after upgrading and then stay cached, and the upgrade-path check discovers the derived version instead of hard-coding one that drifts at every accounting bump. (#1213, #1234, #1235) Thanks @MiguelMachado-dev and @avs-io.

## Fixed (cont. 1)

- The desktop Trend and Spend charts group models the same way codeburn models does. The per-day rows behind those charts were built from the raw provider and model string while codeburn models merged by alias-resolved canonical id, so the same day's data produced two different ideas of what counts as one model: the Trend tooltip listed minimax/MiniMax-M3 and MiniMaxAI/MiniMax-M3 as separate rows against a single "MiniMax M3" row in the command. history.daily[].topModels now merges by the same normalized display name, and a merged row carries a new optional rawModels field so a cached and an uncached route stay visible; codeburn models gains the same field in its JSON, and the desktop tooltip appends the route list when more than one raw id fed a segment. Both changes are add-only to the CLI and app payload contract. Fixes #1239. (#1241)

## Fixed (cont. 2)

- codeburn plan estimates Copilot AI credits and says when the total is incomplete instead of printing a confident wrong number. Only the Copilot CLI's ~/.copilot/session-store.db rows carry an exact credit figure, so VS Code chat sessions, transcripts, the OTel database, JetBrains stores and the CLI session-state JSONL contributed nothing: the headline could read 3.9 / 20000 AI Credits while GitHub showed 19,326. Requests without an exact figure are now estimated from tokens at the model's listed API rate with 1 credit equal to $0.01, which is how GitHub bills credits including the cache-read and cache-write split, and the headline says so whenever anything is estimated, for example Copilot Max: ~9800 / 20000 AI Credits (estimated; 4 of 473 requests carry GitHub's exact figure). The bar and percentUsed follow the estimate while any request is unrated and the exact figure once every request carries one, and a session that carries any exact figure is never estimated on top of, so paired store rows and JSONL twins cannot double count. New add-only plan fields are estimatedCredits, creditRatedCalls, creditUnratedCalls and creditsNote; docs/providers/copilot.md documents which sources carry exact credits. Fixes #1199. (#1201)
