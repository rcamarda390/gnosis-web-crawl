---
title: "Changelog: Added (cont. 3)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (cont. 3)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-55.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-57.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (cont. 3).

## Added (cont. 3)

- Optimize findings say what to do with them and where their number came from. Every finding now carries a class and a basis, and every surface groups by it: Fix now (apply-able) for findings codeburn optimize --apply can write itself, Habits for the behavioural ones, FYI for informational ones whose cost may be justified. A finding only counts as apply-able when a plan can actually be built for that instance, so an mcp-deferral-off caused by Vertex policy or a shell-profile override is grouped as a habit rather than promising a fix that does not exist. Alongside it, each finding is marked measured (summed from provider-counted usage) or estimated (a schema-size or recovery-fraction model), with the split reported in the header as N measured · M estimated in place of the blanket "Estimates only." footer. Sessions whose cost the provider never reported are kept out of the cost-outliers peer comparison, and a provider that only ever estimates gets the finding marked estimated rather than dropped. --format json gains class and basis per finding plus summary.measuredSavingsUSD (existing fields unchanged), and the new docs/optimize.md covers what is scanned, exactly what --apply may write, and how to read the health grade.

- CODEBURN_CACHE_SCOPE=all forces a full session-cache read. A ranged query reads only the month shards that can contribute a turn to it, which is a real behaviour change on a warm cache; this is the escape hatch for the case where a number looks wrong and you want to know whether the scoped read is why. Set it and every load ignores its scope and reads every shard, one-shot runs and the resident codeburn serve alike. It is a read policy, not an input to any cache fingerprint: setting or unsetting it re-parses nothing and invalidates nothing.

## Added (cont. 4)

- The interactive dashboard opens on Today, and falls back to 7 days when today is empty. Only the CLI TUI ever defaulted to 7 days; the desktop app and the web dashboard already opened on Today and needed the fallback half alone. The TUI takes the auto path only when -p came from the default rather than from you, with no --day and no --from/--to, and only on a TTY - so piped runs, --format json/csv/markdown, report, sessions and models stay on week, byte for byte. The probe costs nothing: it is the today slice of the parse the dashboard already runs, and it counts sessions rather than projects, because a project can survive the slice on a subagent anchor with no sessions behind it. The period strip shows what actually opened, keys 1-6 and every explicit selection win over the fallback, and the app's persisted defaultPeriod preference always wins. On a cold cache an empty today costs one extra repaint - the first paint's file floor is Today's, so the 7-day view is re-painted once on the wider floor from the cache pass one just wrote, about 2.3s on a 16.7k-file corpus and only when the cache is empty and the day unused. (#1113)

## Added (OrcaRouter)

- OrcaRouter sessions now price and label like the model they route to. OrcaRouter is a gateway that exposes route ids (orcarouter/auto, orcarouter/fusion, …) plus plain upstream ids (deepseek/deepseek-v4-pro), and reports the upstream id that actually ran in the completion response's model field. The orcarouter/ prefix is now a routing wrapper like cmd/ / antigravity/, so a routed spelling prices at its upstream LiteLLM row instead of $0; orcarouter/auto stays unpriced (the smart route lands on a Qwen/Llama flash model - a Sonnet alias would overprice it) and the fusion routes alias to their current openai/gpt-oss-120b target (live completion model field, 2026-08); and an unknown vendor nested inside the route still fails closed. Daily cache v29 so warm days re-derive the new prices.
