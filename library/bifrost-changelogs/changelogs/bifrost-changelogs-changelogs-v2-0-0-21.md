---
title: "v2.0.0: 🐙 Closed GitHub Issues (cont. 21)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐙 Closed GitHub Issues (cont. 21)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-20.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐙 Closed GitHub Issues (cont. 21).

## 🐙 Closed GitHub Issues (cont. 21)

* feat: add a no-op HTTPTransportPreAuthHook for the new pre-authentication transport phase
* chore: upgraded core to v1.8.0 and framework to v1.6.0

routing

1.0.0

* feat: initial release: the routing rules engine (rules/) and the complexity router (complexity/) are extracted from the governance plugin into a dedicated routing plugin that depends on governance through a small Governance interface; it runs at priority 5, after governance has stamped the virtual key scope, and calls PublishRoutingAllowlist and LoadBalanceProvider after rule evaluation so both act on the post-rule model (the HasRules early return moved into applyRoutingRules so provider materialization still runs with no rules configured); routing rules and complexity analyzer config endpoints are served by RoutingHandler at /api/routing/rules and /api/routing/complexity-analyzer-config, with the legacy /api/governance/* paths registered as deprecated aliases on the same handlers
* feat: complexity routing extracts text from mixed-modality user turns (text plus image, file or audio blocks) instead of skipping the turn, and still produces no input for turns with no text at all

semanticcache

1.6.0

* feat: add a no-op HTTPTransportPreAuthHook for the new pre-authentication transport phase
* chore: upgraded core to v1.8.0 and framework to v1.6.0

telemetry

1.6.0

## 🐙 Closed GitHub Issues (cont. 22)

* feat: bifrost_overhead_latency_microseconds histogram measured across the HTTP transport hooks as total request time minus time blocked on upstream provider sockets, with a microsecond-scale bucket set
* chore: x-bf-prom-* request headers are no longer consumed as Prometheus label dimensions in collectPrometheusKeyValues and applyCustomLabels (the prefix is still stripped from forwarded requests), and legacy gen_ai.* attribute emission is removed
  > [!WARNING]
  >
  > Deployments that relied on x-bf-prom-* request headers to add Prometheus label dimensions lose those labels; use the supported custom label configuration instead.
* feat: add a no-op HTTPTransportPreAuthHook for the new pre-authentication transport phase
* chore: upgraded core to v1.8.0 and framework to v1.6.0
