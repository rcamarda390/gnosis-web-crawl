---
title: "v2.0.0: ✨ Features (cont. 7)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: ✨ Features (cont. 7)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-4.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-6.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: ✨ Features (cont. 7).

## ✨ Features (cont. 7)

* Alerting Configuration - Alerting schema in config.schema.json with declarative channels and CEL-based rules, Helm chart support, and enterprise fallback pages
* Canonical Model Names - Dashboard model rankings now show canonical model names instead of inference-profile IDs (thanks [@satyamkrishna](https://github.com/satyamkrishna)!)
* OAuth2 Hardening - Allowlist for private-use redirect URI schemes (RFC 8252 §7.1) and a shouldSweep gate on the OAuth2 sweep worker
* Mirrored Schema Support - schema_url / BIFROST_SCHEMA_URL for mirrored schema locations in isolated deployments
* Vertex Single-Region Config - Enforce single-region configuration in Vertex key config
* Helm Chart Updates - bifrost.alerting, audit-log object storage, postgresql.external.port string support, and bifrost.mcp.toolGroups[*].id
* ChatGPT Passthrough - Added a ChatGPT passthrough route on the OpenAI integration with dedicated request handling
* Edge Fallback Pages - Added fallback pages for Bifrost Edge control views (config, devices, inventory) backed by governance resolver support
* Agent Handover View - Added an agent handover page with seeded end-to-end data support
* First-Time Setup Token - A setup token gates first-time setup so a fresh deployment is not open to the world, and the onboarding checklist is back, completing its dashboard auth step on SSO deployments

## 🐞 Fixed

* Structured Output Schema Order - response_format JSON schemas are forwarded byte-for-byte to OpenAI, Anthropic, Bedrock, Gemini and Cohere so the model generates fields in the caller's declared order instead of a re-sorted one
* Thinking Block Typing on Streams - Reasoning items carrying both an encrypted payload and a visible summary open as thinking blocks instead of redacted_thinking
* Replayed Thinking Blocks via bedrock/ Prefix - Content-less tool_result blocks are kept, interleaved block order is preserved, incomplete maps to error on Converse, and pending reasoning is consumed by its owning item, so multi-turn tool use no longer wedges
* Gemini 400s on Claude Code Traffic - Trailing assistant prefills are trimmed and mid-conversation system turns are inlined for Gemini/Vertex; extra_fields is echoed on /anthropic/v1/messages
* Bedrock Tool Use IDs - IDs longer than 64 characters or outside Bedrock's charset (such as Gemini thought-signature IDs) are aliased deterministically on both tool_use and tool_result
* Azure Responses Stream Errors - Terminal error and response.failed events inside an already-open HTTP 200 SSE stream are surfaced as errors with their nested type, code and message (thanks [@dani29](https://github.com/dani29)!)
* GenAI SSE Heartbeats - GenAI streams delimit heartbeat comments so Google SDK clients preserve the following event, while older openai-go clients keep the bare heartbeat (thanks [@dani29](https://github.com/dani29)!)
* OpenCode max\_tokens - max_tokens is preserved for OpenCode-compatible chat endpoints (thanks [@Alex-wangyang](https://github.com/Alex-wangyang)!)
* HuggingFace Streaming Usage - HuggingFace is no longer listed as omitting the [DONE] marker, and stream_options.include_usage defaults on its chat streaming path, so streamed calls stop reporting zero tokens and zero cost (thanks [@elliottrabac](https://github.com/elliottrabac)!)
