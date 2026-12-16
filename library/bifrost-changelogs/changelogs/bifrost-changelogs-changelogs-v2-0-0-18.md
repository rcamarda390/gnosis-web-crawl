---
title: "v2.0.0: 🐙 Closed GitHub Issues (cont. 15)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐙 Closed GitHub Issues (cont. 15)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-17.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-19.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐙 Closed GitHub Issues (cont. 15).

## 🐙 Closed GitHub Issues (cont. 15)

* feat: new pricing columns and cost computation: megapixel-tier image fields (output_cost_per_image_above_{4,8,16,32,64}_megapixels) with a unified pixel-count tier ladder in computeImageOutputCost; per-size and joint size+quality image rates for 1024x1536 and 1536x1024 with a priority chain of size+quality, quality-only, size-only, then flat per-image rate, and parseImageDimensions so portrait and landscape sizes with equal pixel counts price correctly; input_cost_per_query for rerank; and ultrafast service tier rates
* feat: notifications store: TableNotification, NotificationStore, CreateNotification and ListNotifications with JSON-serialized role IDs
* feat: gencache generation-stamped memo cache, with GetProvidersForModel and GetModelsForProvider memoized until any backing store advances its write generation
* feat: DimensionScope in queryscope and applyDimensionCeiling on rankings, histograms and key-pair queries so grouped analytics only expose organisation ids the caller may see; getAvailableFilterData no longer passes an empty id list to the redaction lookups, which returned every row
* feat: ObservabilityLimits (per-plugin semaphore size and inject timeout) with context-bounded Inject calls and DeadlineExceeded accounting
* feat: GetSharedOauthTokensByConfigIDs batch lookup on the config store so shared-OAuth MCP clients project needs_reauth when their token row is invalidated
* feat: mcp_library_sync_interval: 0 disables MCP library sync (MCPLibrarySyncDisabled), file:// catalog URLs resolve through datasheet.FilePathFromURL without retry backoff, and ResolveFrameworkPricingConfig no longer backfills a zero interval
* feat: ReloadComplexityAnalyzerConfig on ServerCallbacks for the routing handler
* feat: service_tier copied from the processed stream response into StreamAccumulatorResult in ProcessStreamingChunk

## 🐙 Closed GitHub Issues (cont. 16)

* fix: resolve runtime provider together (and variants such as together_ai, matched with strings.Contains) to the datasheet identity for catalog reads and price configured aliases through AliasConfig.ModelName, then ModelID, then the alias key (thanks [@dani29](https://github.com/dani29)!)
* fix: escape every RediSearch special character in TAG query values in the Redis vector store, iterating bytes rather than runes (thanks [@AdityaPainuli](https://github.com/AdityaPainuli)!)
* fix: redact sensitive and identity-aware-proxy request headers at SetTraceRequestHeaders so every connector (Datadog, OTEL, BigQuery, Kafka, Pub/Sub) receives redacted values
* fix: supports_none_reasoning_effort datasheet flag wired through extractSupportedParams and dropUnsupportedParams so models that reason by default get reasoning.effort: "none" instead of losing reasoning
* fix: reject negative tool_sync_interval at UpdateMCPClientConfig and on config file load, treat the value as whole minutes, and carry the stored global interval into GetMCPConfig
* perf: spanHandle carries the *Span pointer so EndSpan, SetAttribute and SpanFromHandle skip the per-call trace and span scan, alongside bulk span attribute writes and reusable delivery timers in the tracing hot path
* chore: remove legacy gen_ai.* attribute emission from the tracer in favor of the canonical bifrost.* keys
* chore: close leaked Postgres pools and a stale hardcoded date in logstore tests
* chore: build with Go 1.26.6
* chore: upgraded core to v1.8.0

> [!WARNING]
>
> This release adds 13 database migrations (7 configstore, 6 logstore). All are additive and reversible: each rollback drops the column, table or index it created, and logs_recreate_matviews_with_cost_breakdown is a no-op both ways because repairMatViewShapes rebuilds mv_logs_hourly on the next startup.
