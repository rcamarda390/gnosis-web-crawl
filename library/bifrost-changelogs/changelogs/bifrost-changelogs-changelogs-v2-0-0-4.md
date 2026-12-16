---
title: "v2.0.0: ✨ Features (cont. 5)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: ✨ Features (cont. 5)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-3.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-5.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: ✨ Features (cont. 5).

## ✨ Features (cont. 5)

* Air-Gapped MCP Catalog - mcp_library_sync_interval: 0 disables catalog sync and file:// URLs load the MCP server library from disk
* MCP Log Redaction and Plugin Logs - MCP tool logs carry redaction mappings and plugin logs
* Splunk Connector Configuration - config.schema.json, Helm values and dashboard entries for the Splunk HEC observability connector
* Helm Broker Clustering - bifrost.cluster.type: broker with broker address, port and TLS settings alongside the existing mesh transport
* HTTP/2 Ping Interval in the UI - Provider network configuration exposes http2_ping_interval_in_seconds
* Status Code Badges - Error and passthrough logs show the upstream HTTP status code in the log detail header
* Server-Side Tool Calls in Logs - web_search_call, code_interpreter_call and similar Responses items render their full payload in the log detail view
* Gemini Server-Side Tool Calls - Gemini toolCall/toolResponse parts surface as web_search_call items with their own call ID and queries, unmapped tool types are preserved on the native round-trip, and each thoughtSignature appears exactly once on replay
* Bedrock VPC Endpoints - AWS Bedrock keys can target VPC endpoints
* W3C Trace ID Propagation - Requests carry a W3C trace ID on the context
* Durable Background Jobs - New sidekiq background-job table, store methods, and runner with recovery and reaper; cost recalculation migrated to a durable, resumable and cancellable job with polling instead of SSE
* Separate OTEL Metrics Pipeline - The OTEL collector supports a metrics tab independent of traces, plus separate headers for traces and metrics
* Grouped Logs View - The logs table groups fallback chains under expandable roots backed by the new roots_only filter with child aggregates, and the model catalog persists tab, search and provider in the URL

## ✨ Features (cont. 6)

* User Agent and App Attribution - Logs and MCP tool logs record user agent, app, source, decision, app key and device ID, with custom user-agent mapping and dashboard dimension rankings; MCP tool logs observed by the Bifrost Edge agent can be ingested with device, app key, decision and source attribution
* S3 Log Export Metadata - Additional metadata is written alongside S3 log exports
* Matview Maintenance Off Switch - matview_refresh_interval accepts "off" to disable logstore matview maintenance entirely (thanks [@jeremym-tanium](https://github.com/jeremym-tanium)!)
* Video Request Info in Logs UI - Video requests surface their details in the logs UI
* Shell Rewriter Hook - The UI handler exposes a ShellRewriter hook for pre-hydration HTML rewriting
* Custom Branding - Logo and icon branding support with an OSS fallback stub, cached in localStorage to prevent a logo flash on load
* User Assignment on Virtual Keys - Users can be assigned from the virtual key sheet
* Quarterly Budgets - Quarterly budget windows with a configurable fiscal year start for customers and virtual key provider configs, surfaced in budget labels
* Sarvam AI Provider - Added Sarvam AI as a first-class provider with chat, text-to-speech, and speech-to-text support (thanks [@Purvi09](https://github.com/Purvi09)!)
* ElevenLabs Sound Effects - Added text-to-sound generation support via /v1/sound-generation (thanks [@SecretSun](https://github.com/SecretSun)!)
* Bedrock Project Scoping - Added optional project_id to Bedrock and Bedrock Mantle key configs with per-alias overrides for Bedrock, Bedrock Mantle, and Vertex, plus UI support
* Trace Redaction - Phase-scoped redaction and revealing, transient redaction data field for guardrails, and trace content redaction before connector export
* Audit Log Object Storage - S3/GCS object storage config schema for audit log archival
