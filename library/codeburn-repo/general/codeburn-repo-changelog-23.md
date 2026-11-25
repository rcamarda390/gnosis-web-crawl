---
title: "Changelog: Changed (cont. 8)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Changed (cont. 8)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-22.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-24.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Changed (cont. 8).

## Changed (cont. 8)

- Devin is priced from tokens, like every other provider, and no longer needs to be configured before it appears. Devin's transcripts stopped carrying committed_acu_cost (it is null in current builds), so a provider that converted ACUs to dollars had nothing to convert and hid every session until a devin.acuUsdRate was set by hand. Cost now comes from each step's own prompt_tokens/completion_tokens/cached_tokens and the model that produced it (generation_model per step, falling back to the session's model), priced through the same tables as Claude Code and Codex. Devin reports OpenAI-style prompt tokens with the cached share counted inside them, so that share is subtracted from input rather than billed twice. A model the tables do not carry (today swe-2-high) costs $0 and warns once, rather than being priced off a neighbour. The devin.acuUsdRate config key is gone, along with the ACU Conversion field in the menubar's Settings → Devin tab that wrote it; the key is ignored if still present in ~/.config/codeburn/config.json, and the Devin tab is now the standard provider connection pane. Task text comes from the session's own user turns, which real transcripts mark with source: "user" rather than is_user_input, falling back to the sessions.db title and then to the session's first prompt_history prompt. (#1469)
- Quota colours use one set of bands everywhere: green under 60%, yellow to 70%, orange to 95%, red from 95%. The flame, the popover rows and the Capacity Dock rings each had their own thresholds; the dock now reads the same severity the flame does. (#1355)
- Superseded cache files are swept after 14 days. Session-cache, Codex result and Cursor result files left behind by a version bump can be 100MB or more each; they are removed once untouched for 14 days, at most once a day. The daily cache and the Hermes ledger are never swept, because they carry sealed days that a version bump adopts rather than re-derives. (#1511)

## Fixed

- OpenClaw and Pi lose the cost they reported the same way Warp did, and it is fixed the same way. Both write what a message actually cost into usage.cost.total, and neither was on the reported-cost pass-through, so every read, cold as well as warm, replaced it with a token estimate. On fixtures that is $0.011325 reported against $0.056495 billed for OpenClaw and $0.012908 against $0.409660 for Pi. The rule is now per call rather than per provider: a cost that came from the tool's own record is carried through the cache and served verbatim, while a call whose reported cost is absent or zero (Pi writes total: 0 for xai-oauth, OpenClaw omits the field) keeps storing no cost at all, so it is still re-priced from its tokens and a later pricing update reaches it. Both providers' parse versions move, so already-cached calls re-derive once and the daily cache rebuilds the affected days from the transcripts, which are still on disk. omp, which shares Pi's parser, is unchanged. The growing chain of provider names behind this decision is now one named REPORTED_COST_PROVIDERS set with the same membership. (#1511)
