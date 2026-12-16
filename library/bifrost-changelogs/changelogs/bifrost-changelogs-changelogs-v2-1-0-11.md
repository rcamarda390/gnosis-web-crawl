---
title: "v2.1.0: 🐙 Closed GitHub Issues (cont. 4)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.0: 🐙 Closed GitHub Issues (cont. 4)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-10.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-12.md
---

# v2.1.0

> Source: https://docs.getbifrost.ai/changelogs/v2.1.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.0: 🐙 Closed GitHub Issues (cont. 4).

## 🐙 Closed GitHub Issues (cont. 4)

* feat: add semantic complexity routing contracts, vector store and embedding executor, LLM classifier fallback, session-aware routing and the 750-phrase limit; rename BifrostCacheDebug, BifrostGuardrailDebug and BifrostRoutingDebug to *Metadata with type aliases, and rename the routing_debug field to routing_metadata
* feat: support native raw request redaction for Anthropic and Gemini passthrough and add RawStreamTextCodec with a paused buffer transform for native SSE redaction
* feat: route Azure DeepSeek Responses requests from coding harnesses to chat completions, fall back for models without a Responses endpoint, and gate it on compat.azure_deepseek
* feat: split converter processing into individual span buckets and add the overhead spans export toggle
* feat: persist the served model from the provider response
* feat: record MCPConnectionFailure on client state
* feat: remove the plugin version field in favour of hash-based reconciliation
* fix: patch fasthttp to remove races when closing streams, drain abandoned streams so upstream connections return to the pool, terminate streams that send only heartbeats after usage, and add does_not_send_done_marker for custom providers
* fix: alias assistant reasoning_content for Groq and Cerebras instead of stripping it
* fix: populate summary_index, summary text and signatures on reasoning_summary_* stream events for Anthropic, Bedrock and Gemini
* fix: derive chat finish_reason from the Responses terminal state and incomplete details
* fix: emit proper terminal events for Anthropic response.incomplete and response.failed instead of truncating, and synthesize a missing terminal text suffix from output_text.done
* fix: route Anthropic-on-Vertex passthrough usage and stream terminal detection through the Anthropic parsers
* fix: remove raw body passthrough when the provider does not support the output config format
* fix: route Bedrock models to Converse

## 🐙 Closed GitHub Issues (cont. 5)

* fix: keep standalone thoughtSignature parts with empty text on native GenAI
* fix: use max_tokens instead of max_completion_tokens for Ollama
* fix: send rerank documents as Cohere v2 strings, not objects (thanks [@AdityaPainuli](https://github.com/AdityaPainuli)!)
* fix: handle reasoning efforts for Azure providers
* fix: thinking block modification error on replay
* fix: skip custom providers in list models when the request is not allowed to use them
* fix: pass the MIME type in file responses
* fix: retry video job polling and record video debug data
* fix: translate cache_control breakpoints for OpenRouter Claude models on the Responses API
* fix: block Teredo addresses in the dial-time SSRF guard and run MCP auth through SSRF checks

Framework

1.6.1
