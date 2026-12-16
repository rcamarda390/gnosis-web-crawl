---
title: "v2.0.0: 🐞 Fixed (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐞 Fixed (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-5.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-7.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐞 Fixed (cont. 1).

## 🐞 Fixed (cont. 1)

* Provider Key Name on Update - A key PUT that omits name no longer clears it, and already-exists errors keep their constraint detail (thanks [@cpsc](https://github.com/cpsc)!)
* Bedrock Mantle Streaming - Bedrock Mantle is registered in ProviderSendsDoneMarker so streams end after finish_reason
* URL-Sourced Files and Images - gs:// URIs go to Gemini/Gemma as fileData.fileUri and are read from Cloud Storage for Claude-on-Vertex, s3:// references go to Bedrock Converse as s3Location, Bedrock rerank synthesizes the foundation-model ARN from a bare model ID, OpenAI file blocks keep file_url, non-http schemes pass through on the OpenAI and native-Anthropic paths, and Gemini always emits a candidate with its finish reason and drops payload-free parts
* Together and Alias Pricing - The management catalog resolves runtime provider together to the datasheet identity and prices configured aliases through their target model (thanks [@dani29](https://github.com/dani29)!)
* Redis Vector Store TAG Escaping - All RediSearch special characters are escaped in TAG query values (thanks [@AdityaPainuli](https://github.com/AdityaPainuli)!)
* MCP Tool Sync Interval Corruption - Toggling an MCP client's enable/disable switch no longer corrupts tool_sync_interval; the value is a whole number of minutes, negative values are rejected instead of silently disabling sync, and re-enabling a per-call client restarts its discovery cycle
* MCP Tool Map Staleness - SetClientTools replaces the in-memory tool map instead of merging, so tools removed upstream leave memory once the database has dropped them
* SSE Reconnect Identity - OnConnectionLost on SSE MCP clients is gated on connection identity so a stale connection cannot tear down its replacement
* Connector Header Redaction - Authorization, x-api-key, Cloudflare Access and AWS ALB OIDC headers are redacted before export to every observability backend

## 🐞 Fixed (cont. 2)

* Vertex Mixed Tools - Vertex AI accepts function declarations and Google Search in the same request without includeServerSideToolInvocations, and search localization via retrievalConfig.latLng is preserved
* Gemini Tool Preference - When tool combination is disabled, function declarations win over Google Search so the model can still call the caller's tools
* Bedrock Stop Reasons - Bedrock content_filter and guardrail_intervened stop reasons map to incomplete status with a content_filter reason
* Encrypted Reasoning on Compaction - The fail-soft that strips encrypted_content before retrying a rejected request also covers /v1/responses/compact and count-tokens requests, and recognizes Anthropic's redacted_thinking rejection
* DAC-Scoped VK Reads - from_memory virtual key reads are blocked for DAC-scoped callers
* Path Normalization Auth Bypass - Fixed a path normalization flaw that allowed auth to be bypassed
* Minimal Reasoning Effort on GPT-5 Models - reasoning_effort: "minimal" is preserved for GPT-5-family OpenAI models instead of being downgraded to low (thanks [@jitokim](https://github.com/jitokim)!)
* Gemini Truncated Response Finish Reason - Truncated Gemini responses report MAX_TOKENS instead of OTHER (thanks [@AdityaPainuli](https://github.com/AdityaPainuli)!)
* Null Tool-Call Function Name on Streaming - Streaming continuation deltas no longer materialize an absent tool-call function name as null (thanks [@AdityaPainuli](https://github.com/AdityaPainuli)!)
* Bedrock Document Uploads - Fixed Bedrock file handling in inference so office and PDF documents sent as OpenAI type: "file" are accepted
* xAI Usage Cost - Fixed USD cost ticks for xAI usage
* Governance List-Models Call - Budgets and rate limits no longer trigger a list-models call
* Realtime Response Create Input - Guarded response.create input
