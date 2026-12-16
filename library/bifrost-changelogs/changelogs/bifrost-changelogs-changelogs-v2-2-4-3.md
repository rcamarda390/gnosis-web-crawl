---
title: "v2.2.4: 🐙 Closed GitHub Issues (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.4.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.4: 🐙 Closed GitHub Issues (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-4.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-4-2.md
---

# v2.2.4

> Source: https://docs.getbifrost.ai/changelogs/v2.2.4.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.4: 🐙 Closed GitHub Issues (cont. 1).

## 🐙 Closed GitHub Issues (cont. 1)

* fix: routing fallbacks in the legacy provider/model string form are re-parsed at route time, so custom providers registered after the rules were decoded at boot are no longer dropped; object-form fields are trimmed on decode
* fix: model histogram queries exclude rows with an empty model, so list\_models, file and batch operations no longer appear as an unnamed series
* chore: upgraded core to v1.11.0

compat

0.3.4

* chore: upgraded core to v1.11.0 and framework to v1.7.5

governance

1.8.4

* fix: startup resets and the periodic reset worker start through StartResetWorkers after all governance state is hydrated, so a calendar-aligned budget is never reset on a creation-anchored boundary during boot
* fix: team-owned budgets and rate limits keep the team's calendar\_aligned value after a restart or config reload
* chore: upgraded core to v1.11.0 and framework to v1.7.5

jsonparser

1.6.7

* chore: upgraded core to v1.11.0 and framework to v1.7.5

logging

1.8.4

* chore: upgraded core to v1.11.0 and framework to v1.7.5

maxim

1.7.7

* chore: upgraded core to v1.11.0 and framework to v1.7.5

mocker

1.6.7

* chore: upgraded core to v1.11.0 and framework to v1.7.5

modelcatalogresolver

1.1.7

* chore: upgraded core to v1.11.0 and framework to v1.7.5

otel

1.5.7

* chore: upgraded core to v1.11.0 and framework to v1.7.5

prompts

1.1.7

* chore: upgraded core to v1.11.0 and framework to v1.7.5

routing

1.1.4

* fix: rule fallbacks resolve legacy provider/model strings at route time, so custom-provider fallbacks survive a restart
* feat: a fallback that names no known provider is reported in the request's routing log with the rule name and the configured entry instead of being skipped silently
* chore: upgraded core to v1.11.0 and framework to v1.7.5

semanticcache

1.6.7

* chore: upgraded core to v1.11.0 and framework to v1.7.5

telemetry

1.8.3

* chore: upgraded core to v1.11.0 and framework to v1.7.5
