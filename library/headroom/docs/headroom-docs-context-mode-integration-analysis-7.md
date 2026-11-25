---
title: "context-mode → Headroom: enterprise plugin & variant analysis: 8. Follow-up verification (cont. 2)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/context-mode-integration-analysis.md
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use context-mode → Headroom: enterprise plugin & variant analysis: 8. Follow-up verification (cont. 2)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-context-mode-integration-analysis.md
  - by-subject/headroom/docs/headroom-docs-context-mode-integration-analysis-6.md
---

# context-mode → Headroom: enterprise plugin & variant analysis

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/context-mode-integration-analysis.md · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use context-mode → Headroom: enterprise plugin & variant analysis: 8. Follow-up verification (cont. 2).

## 8. Follow-up verification (cont. 2)

Headroom publishes no benchmark results. benchmarks/ is 29 runner scripts with no committed
results artifacts, so no like-for-like number exists to compare against context-mode's 96%. The
comparison has to be run. The harness is there and is unusually strong on exactly the axis that
matters: prefix_cache_benchmark.py, cache_bust_trace_report.py, cache_validation_bundle.py,
synthetic_token_cache_bust_report.py, proxy_mode_benchmark.py, agent_cost_benchmark.py,
real_world_agent_benchmark.py. Use it to *prove* the §1 cache-safety claim empirically rather than
asserting it — a measured "zero cache-bust events" result is the strongest possible artifact for the
No-Proxy Edition.

Bonus finding — the platform axes are orthogonal.
docs/platform-feature-matrix.json (schema v1, updated 2026-07-06) tracks coverage across
["linux", "macos", "windows"] — Headroom's platform axis is operating system. context-mode's
platform axis is agent host (18 of them). Headroom tracks no host-coverage matrix at all. P2
therefore fills a dimension that does not currently exist in Headroom's own feature accounting,
which also means it needs a second matrix rather than new rows in this one.

*Process note:* six subagents were dispatched across this analysis and all six stalled at the
600-second watchdog; one reported "Bash is temporarily unavailable" before dying, so the failures
were tool-layer, not analytical. Every finding in this document was verified directly.
