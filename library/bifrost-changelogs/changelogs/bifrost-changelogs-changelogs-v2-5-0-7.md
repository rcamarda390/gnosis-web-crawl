---
title: "v2.5.0: 🐙 Closed GitHub Issues (cont. 5)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.5.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.5.0: 🐙 Closed GitHub Issues (cont. 5)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0-6.md
---

# v2.5.0

> Source: https://docs.getbifrost.ai/changelogs/v2.5.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.5.0: 🐙 Closed GitHub Issues (cont. 5).

## 🐙 Closed GitHub Issues (cont. 5)

* fix: drop-params resolves key aliases when looking up supported params
* chore: upgraded core to v1.15.0 and framework to v1.12.0

governance

1.12.0

* feat: per-caller connect tool for MCP clients with per-user discovery
* feat: treat the Gemini Interactions agent as the model and count a run as one request
* fix: evaluate code mode meta tools like any tool call
* fix: relays match passthrough for headers and streams
* chore: upgraded core to v1.15.0 and framework to v1.12.0

jsonparser

1.6.15

* chore: upgraded core to v1.15.0 and framework to v1.12.0

logging

1.12.0

* feat: record caller IP (opt-in) and user email on LLM, MCP and relay logs
* feat: record MCP input\_required rounds linked by round\_trip\_id and MCP Apps use
* feat: relay logging matches LLM logs for capture, status and stale-row eviction
* feat: bill each Gemini Interactions run once and name the agent on poll records
* feat: multiple values per metadata filter key
* fix: skip MCP log entries for sign-in prompts
* fix: relays match passthrough for headers and streams
* chore: upgraded core to v1.15.0 and framework to v1.12.0

maxim

1.7.15

* chore: upgraded core to v1.15.0 and framework to v1.12.0

mocker

1.6.15

* chore: upgraded core to v1.15.0 and framework to v1.12.0

modelcatalogresolver

1.1.15

* chore: upgraded core to v1.15.0 and framework to v1.12.0

otel

1.6.5

* fix: relay metrics match passthrough for headers and streams
* chore: upgraded core to v1.15.0 and framework to v1.12.0

prompts

1.1.15

* chore: upgraded core to v1.15.0 and framework to v1.12.0

routing

1.3.0

* feat: confidence thresholds for decision model routers
* fix: routing rules fall back when the primary target returns 4xx
* fix: scope complexity session state per subagent
* chore: upgraded core to v1.15.0 and framework to v1.12.0

semanticcache

1.7.5

* fix: preserve explicitly reported zero token usage
* chore: upgraded core to v1.15.0 and framework to v1.12.0

telemetry

1.9.5

## 🐙 Closed GitHub Issues (cont. 6)

* fix: requests dropped before enqueue no longer count as upstream traffic
* fix: relay metrics match passthrough for headers and streams
* chore: upgraded core to v1.15.0 and framework to v1.12.0
