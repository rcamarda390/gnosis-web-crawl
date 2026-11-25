---
title: "Changelog: Fixed (cont. 6)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 6)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-71.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-73.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 6).

## Fixed (cont. 6)

- Codex calls attributed from session metadata no longer carry a stale model. The Buffer fast path scanned session_meta for the first "model" string anywhere in the payload, so a nested base_instructions.provenance.model was read as if it were payload.model - and since the model is last-writer-wins state, that wrong value was credited to every call before the rollout's first turn_context and to every call after any mid-file session_meta (29 of 1380 rollouts on one real corpus carry a late session_meta, and 57 record usage before any turn_context). Direct payload fields are now read depth-aware, which is what the non-fast JSON.parse path always did. Codex sessions re-parse once (~9s on a 4 GB rollout corpus) and the daily cache re-derives once off the warm session cache, a global re-derivation of every day and every provider since it has no per-provider invalidation; it moves per-model attribution, and clears any rollup an earlier parse change had left stale. Days whose transcripts have partly aged out are held by the never-lose guard: on a real 110-day cache no day lost value and none disappeared - 100 days came back identical and 9 grok days rose by $19.80 in total. Thanks @timdp. (#1040)
- Codex session_meta cwd / session id / originator follow the same depth-1 window as model. #1040 fixed nested provenance.model; the compact Buffer path still took the first cwd, session_id, originator, name, forked_from_id or model_provider anywhere in the payload, so a dynamic_tools[].name (or any same-named nested key) could steal the top-level field. Those strings now use the existing payload-depth-1 scan. Function-call name on other event types is unchanged. Codex sessions re-parse once. (#1045)

## Fixed (cont. 7)

- Plan rows for sticker-price presets read as a budget instead of live provider quota. There is no Grok quota endpoint, so a SuperGrok row was parsed API-equivalent spend divided by the plan's sticker price on a monthly reset - but the TUI labelled that math "plan" and "reset", which next to a client showing xAI's real weekly window read as CodeBurn being wrong. The bars and the arithmetic are unchanged; the words are not. Both the dashboard and the desktop app now say the number is an API-equivalent monthly budget and not a live provider window, in the same wording on both surfaces, and for every preset rather than as a SuperGrok special case. The window is anniversary-based (plan.resetDay, settable with codeburn plan set --reset-day), so it is called a budget reset rather than a calendar one. The row was also shortened to fit 80 columns: at that width the percentage and the projected month were being truncated away, including on custom plans, whose label carries the provider.
