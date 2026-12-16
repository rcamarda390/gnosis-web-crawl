---
title: "v2.9.0: 🗄️ Database Migrations (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.9.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.9.0: 🗄️ Database Migrations (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-9-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-9-0-3.md
---

# v2.9.0

> Source: https://docs.getbifrost.ai/changelogs/v2.9.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.9.0: 🗄️ Database Migrations (cont. 3).

## 🗄️ Database Migrations (cont. 3)

* feat: object storage peers. A store id, object_storage_peers, and object_store_id on log rows let nodes that share one logs database read and delete payloads in each other's buckets.
* feat: object_storage_routes copy matching logs to route buckets asynchronously, including request types excluded from offload, with per-route written and dropped counts
* feat: configurable object storage tags per log table, using row fields or static and env.VAR values
* feat: relay routes stored in config_relay_routes with stable IDs, and virtual key relay grants scoped to route IDs
* feat: two-stage safeguards classifier config stored globally and per provider, safeguards on log rows, and a safeguard_classifier_only log filter
* feat: raw_request_response_mode stored on providers
* feat: avatar pricing fields output_cost_per_avatar_second and output_cost_per_custom_avatar_second
* fix: job claims are released even when the settle context has ended, so jobs no longer stay in processing until the TTL expires
* fix: job ID columns widened to text
* fix: object tag keys are converted to valid Azure Blob metadata names
* chore: upgraded core to v1.19.0

compat

0.5.10

* feat: Fireworks Rune is treated as a native decision model
* chore: upgraded core to v1.19.0 and framework to v1.16.0

governance

1.12.6

* feat: relay access checks are route-aware for virtual key grants scoped to relay routes
* chore: upgraded core to v1.19.0 and framework to v1.16.0

jsonparser

1.6.21

* chore: upgraded core to v1.19.0 and framework to v1.16.0

logging

1.13.2

* feat: logs record safeguard requests, per-tool outcomes and classifier stages, and hold the parent row until the verdicts arrive
* feat: honor the provider's raw_request_response_mode when storing raw payloads
* chore: upgraded core to v1.19.0 and framework to v1.16.0

maxim

1.7.21

* chore: upgraded core to v1.19.0 and framework to v1.16.0

mocker

1.6.21

* chore: upgraded core to v1.19.0 and framework to v1.16.0

modelcatalogresolver

## 🗄️ Database Migrations (cont. 4)

1.1.21

* chore: upgraded core to v1.19.0 and framework to v1.16.0

otel

1.7.0

* feat: custom_labels option adds user-defined dimensions to OTel metrics (requires metrics_enabled)
* chore: upgraded core to v1.19.0 and framework to v1.16.0

prompts

1.1.21

* chore: upgraded core to v1.19.0 and framework to v1.16.0

routing

1.4.3

* fix: team-scoped and customer-scoped routing rules and model routers match every team and customer on a request, not only the primary one
* feat: safeguard classifier calls keep their configured model and skip routing rules and routers
* chore: upgraded core to v1.19.0 and framework to v1.16.0

semanticcache

1.7.11

* feat: safeguard classifier calls skip the semantic cache
* chore: upgraded core to v1.19.0 and framework to v1.16.0

telemetry

1.9.11

* chore: share custom label filtering and context dimension helpers with the OTel plugin
* chore: upgraded core to v1.19.0 and framework to v1.16.0
