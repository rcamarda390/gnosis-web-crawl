---
title: "v2.3.0: ✨ Features (cont. 19)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ✨ Features (cont. 19)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-10.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-12.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ✨ Features (cont. 19).

## ✨ Features (cont. 19)

* Raw Payload Export to Connectors - Connectors can receive the exact provider request and response bodies. Set export_raw_payloads: true on an OTel profile (or BigQuery) to attach bifrost.raw_request / bifrost.raw_response to LLM spans. It requires store_raw_request_response on the provider, is suppressed by disable_content_logging, and drops bodies over 256 KB. Failed requests export the raw request and the provider's error body. Exposed in the OTel profile form and Helm
* Per-Connector Attribute Denylist - New excluded_attributes on OTel profiles (and the Datadog, Kafka, Pub/Sub, Splunk and BigQuery connectors) drops listed span attributes by exact name, such as gen_ai.request.tools, before export. BigQuery takes column names (for example tools); trace_id and timestamp cannot be excluded. Unknown names are ignored
* Cost Breakdown on Connector Spans - LLM spans now carry a per-category cost breakdown under bifrost.cost.* (input/output/additional sides with text, audio, image, cached read/write, request, reasoning, citation, search queries, guardrail, MCP, semantic cache and routing). gen_ai.usage.cost is still emitted. Plugins can call ctx.CalculateCostBreakdown(resp) for the same split
* App Label on Metrics - Requests are classified by User-Agent into an app value (Claude Code, Cursor, Codex CLI, Cline, Windsurf, API, Other), exported as the bifrost.app span attribute and an app label on request-level Prometheus metrics
* Datadog Metric Dimensions - New Datadog metric_dimensions lists x-bf-dim-* request dimension names to add as DogStatsD metric tags. Dimensions already reached Datadog spans; metrics stay untagged unless listed, to bound cardinality

## ✨ Features (cont. 20)

* Lower Tracing Overhead - Tracing now does only the work attached connectors read: attribute maps, content summaries and export snapshots are skipped when no connector is attached, plugin spans are created only when a connector consumes them, and LLM spans carry a typed payload instead of an untyped attribute bag. Connectors that predate the new interfaces still get everything
* OTel HTTP Semantic Conventions - The root HTTP span now emits the stable OTel HTTP attributes http.request.method (unknown methods become _OTHER with http.request.method_original), http.response.status_code, http.route (the matched route template), url.path, url.scheme and user_agent.original. The deprecated http.method, http.url, http.user_agent and http.status_code are still emitted
* Response Headers Plugin Hook - New HTTPTransportResponseHeadersHook runs once, in reverse registration order, just before response headers are sent, for buffered and streaming responses alike, so plugins can set headers on SSE streams. Content-Length, Transfer-Encoding and Connection cannot be changed and the status code is read-only. Native .so plugins may export the symbol optionally
* Session Grouping in Logs - The grouped logs view collapses all requests that share a session_id under the session's earliest root request, with expandable session rows, session totals and a redesigned expander (tree lines, turn and fallback labels). GET /api/logs gains group_sessions=true (requires roots_only=true; ignored when session_id, parent_request_id or request_id is set), and collapsed rows carry session_child_count, session_total_cost and session_total_tokens
