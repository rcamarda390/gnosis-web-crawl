---
title: "v2.6.0: 🐙 Closed GitHub Issues (cont. 8)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.6.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.6.0: 🐙 Closed GitHub Issues (cont. 8)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-11.md
---

# v2.6.0

> Source: https://docs.getbifrost.ai/changelogs/v2.6.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.6.0: 🐙 Closed GitHub Issues (cont. 8).

## 🐙 Closed GitHub Issues (cont. 8)

* fix: honor SkipKeySelection before catalog-based provider resolution, so bare model names work on keyless passthrough providers (thanks [@cgtarmenta](https://github.com/cgtarmenta)!)
* chore: upgraded Go to 1.27.4, core to v1.16.0 and framework to v1.13.0

otel

1.6.8

* feat: optional apply_trace_dimensions_to_child_spans profile flag merges x-bf-dim-* dimensions onto every exported span; span attributes win on conflict, reserved keys are skipped (thanks [@devin-williams](https://github.com/devin-williams)!)
* chore: upgraded Go to 1.27.4, core to v1.16.0 and framework to v1.13.0

prompts

1.1.18

* chore: upgraded Go to 1.27.4, core to v1.16.0 and framework to v1.13.0

routing

1.4.0

* feat: model routers - named routers classify requests into tiers and route each tier to weighted targets with fallbacks, by scope, CEL condition and priority
* feat: complexity router phrase suggestions - sampled request capture, scheduled clustering within a budget, impact replay, add-phrases and backfill from logs, and statement classification
* chore: upgraded Go to 1.27.4, core to v1.16.0 and framework to v1.13.0

semanticcache

1.7.8

* chore: upgraded Go to 1.27.4, core to v1.16.0 and framework to v1.13.0

telemetry

1.9.8

* feat: bifrost_provider_queue_wait_seconds histogram for time spent waiting for a provider worker
* fix: bifrost_upstream_latency_seconds excludes provider queue wait (thanks [@sam-klaviyo](https://github.com/sam-klaviyo)!)
* fix: bifrost_active_requests no longer leaks on streams cancelled before headers
* chore: upgraded Go to 1.27.4, core to v1.16.0 and framework to v1.13.0
