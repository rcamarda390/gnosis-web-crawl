---
title: "v2.0.0: 🐙 Closed GitHub Issues (cont. 12)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐙 Closed GitHub Issues (cont. 12)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-16.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-18.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐙 Closed GitHub Issues (cont. 12).

## 🐙 Closed GitHub Issues (cont. 12)

* fix: accept a bare model identifier on Bedrock rerank by synthesizing the foundation-model ARN from the resolved region - Rerank is the one Bedrock surface that names its model by ARN rather than by bare ID, so all three rerank drop-ins in the provider harness 400'd on amazon.rerank-v1:0. The partition is derived from the region (aws, aws-cn, aws-us-gov) so GovCloud and China build a correct ARN, and an explicit ARN still passes through untouched
* fix: stop stripping file_url from OpenAI-shaped chat file blocks on marshal - dropping it produced {"type":"file","file":{}} and an upstream complaint about a missing file_id, which hid the fact that a source had been discarded. Providers that cannot take a URL now say so by name, and any OpenAI-compatible endpoint that does accept one keeps working without a Bifrost change
* fix: leave URL content sources Bifrost cannot download in place on the OpenAI and native-Anthropic paths instead of failing the request - only http(s) is fetched, and whether a gs://, s3:// or scheme-less reference is usable is the provider's call, so the source now travels as {"type":"url"} and the platform answers for itself
* perf: JSON serialization on the hot path: shared MCP tools cache their serialized bytes on ChatTool (EnsureSerialized, precomputeToolSerialization) so catalog tools are marshalled once, and OrderedMap.MarshalJSON writes compact JSON directly into a buffer with an inline HTML-safe string escaper instead of re-routing every nested map through MarshalSorted, pinned by a byte-identity fuzz harness

## 🐙 Closed GitHub Issues (cont. 13)

* perf: allocation and tracing reductions on the request path: StartSpanID and SpanFromHandle on the tracer with Span.SetAttributes for bulk writes, a resolved-once attribute block in executeRequestWithRetries, reusable worker delivery timers, Span.Reset keeping map capacity, reservedKeys as a set, pre-sized userValues, logging context reads deferred to the final chunk, no redundant fmt.Sprintf in logger calls, cached plugin span names, compact JSON request bodies, math/rand/v2 in GetRandomString, and a HasPluginLogs guard before draining plugin logs
* chore: remove the legacy gen_ai.*-namespaced Bifrost-internal attribute constants, AttrPromptTokens/AttrCompletionTokens, AttrLegacyRetryCount and the nanosecond AttrTimeToFirstToken in favor of the canonical bifrost.* keys
* chore: build with Go 1.26.6

Framework

1.6.0

## 🐙 Closed GitHub Issues (cont. 14)

* feat: batch accounting: the batch_jobs table and its lifecycle store API (UpsertBatchJob, GetBatchJob, ListDueBatchJobs, ClaimBatchJob, MarkBatchJobAggregateLogWritten, MarkBatchJobGovernanceReported, CompleteBatchJob, MarkBatchJobUnpriceable, FailBatchJob) with runner fencing on claimed_at and user_id, team_id, customer_id and source_log_id attribution so settlement carries the creating request's identity; batch_debug on logs; batch pricing in the model catalog (computeBatchTextCost with catalog batch rates and a 0.5 default ratio, CalculateBatchCostDetailsForUsage, BatchResultsRequest routed through the batch path); and persistRecalcOutcomes shared by foreground and background recalculation (thanks [@SahilChoudhary22](https://github.com/SahilChoudhary22)!)
* feat: input/output/additional cost split: denormalized input_cost, output_cost and additional_cost columns on logs, carried through matviews, ClickHouse, the hybrid store, cost recalculation and the quota API, populated on fallback billing paths, with semantic cache cost folded into additional cost
* feat: Bifrost overhead latency: upstream_latency and overhead_latency columns on logs with avg, p90, p95 and p99 overhead aggregates in mv_logs_hourly, ClickHouse, Postgres percentile_cont and the Go-side SQLite/MySQL histograms, the overhead_breakdown column for the per-span self-time decomposition, and CompleteAndFlushTrace handing connectors a copy of the trace without breakdown spans unless the plugin implements OverheadSpanConsumer
* feat: video_edit_input column on logs for the new video edit request type
