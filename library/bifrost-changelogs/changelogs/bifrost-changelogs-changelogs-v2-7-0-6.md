---
title: "v2.7.0: 🐙 Closed GitHub Issues (cont. 4)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.7.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.7.0: 🐙 Closed GitHub Issues (cont. 4)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0-5.md
---

# v2.7.0

> Source: https://docs.getbifrost.ai/changelogs/v2.7.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.7.0: 🐙 Closed GitHub Issues (cont. 4).

## 🐙 Closed GitHub Issues (cont. 4)

* feat: access check for the MCP session connect endpoint
* fix: a budget or rate-limit charge that lands during a virtual key, team, customer, model config or provider refresh is no longer lost, and a refresh cannot move a reset boundary backward
* fix: budget and rate-limit resets, baseline installs and dumps update usage and its persisted baseline together
* chore: upgraded core to v1.17.0 and framework to v1.14.0

jsonparser

1.6.19

* chore: upgraded core to v1.17.0 and framework to v1.14.0

logging

1.13.0

* feat: relay async jobs are settled into Relay Logs, from the sweeper or from a caller's status check, with the start call's route, names and dimensions on the job row
* fix: typed Gemini interaction runs are billed once
* chore: upgraded core to v1.17.0 and framework to v1.14.0

maxim

1.7.19

* chore: upgraded core to v1.17.0 and framework to v1.14.0

mocker

1.6.19

* chore: upgraded core to v1.17.0 and framework to v1.14.0

modelcatalogresolver

1.1.19

* chore: upgraded core to v1.17.0 and framework to v1.14.0

otel

1.6.9

* feat: settled relay job costs are added to relay cost, without counting a relay call
* fix: metric labels come from the enrichment registry, adding alias, app, routing_engine_used, routing_rule_id, routing_rule_name and complexity_tier
* chore: upgraded core to v1.17.0 and framework to v1.14.0

prompts

1.1.19

* chore: upgraded core to v1.17.0 and framework to v1.14.0

routing

1.4.1

* chore: upgraded core to v1.17.0 and framework to v1.14.0

semanticcache

1.7.9

* feat: a request with prompt_cache_options.prewarm gets its own cache key
* chore: upgraded core to v1.17.0 and framework to v1.14.0

telemetry

1.9.9

* feat: settled relay job costs are added to Prometheus relay cost, without counting a relay call
* chore: upgraded core to v1.17.0 and framework to v1.14.0
