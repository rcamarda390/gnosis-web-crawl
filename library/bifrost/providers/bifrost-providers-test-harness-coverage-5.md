---
title: "Test Harness Coverage: Bifrost-only behaviors"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/test-harness-coverage.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Test Harness Coverage: Bifrost-only behaviors."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-test-harness-coverage.md
  - by-subject/bifrost/providers/bifrost-providers-test-harness-coverage-4.md
  - by-subject/bifrost/providers/bifrost-providers-test-harness-coverage-6.md
---

# Test Harness Coverage

> Source: https://docs.getbifrost.ai/providers/test-harness-coverage.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Test Harness Coverage: Bifrost-only behaviors.

## Bifrost-only behaviors

| Feature | Status |
| - | - |
| Failover via X-Bifrost-Fallback-Models | ✅ |
| Virtual key auth via X-Bifrost-VK | ✅ |
| Sampling-params auto-strip for Opus 4.7+ | ✅ |
| Computer-use generation auto-correct (4.5↔4.6 pairing) | ✅ |
| Rate limit propagation with Retry-After | ❌ |

## Passthrough surface (*_passthrough/*)

Catch-all forwarding routes that strip incoming auth headers and inject Bifrost's configured provider key.

| Feature | OpenAI | Anthropic | Bedrock | Azure | Gemini |
| - | - | - | - | - | - |
| Basic chat | ✅ | ✅ | N/A | ✅ | ✅ |
| Streaming | ✅ | ✅ | N/A | ✅ | ✅ |
| Multi-turn | N/A | ✅ | N/A | N/A | N/A |
| Vision | ✅ | ✅ | N/A | ✅ | ✅ |
| Function calling / tool use | N/A | ✅ | N/A | ✅ | ✅ |
| Structured output (json_schema) | ✅ | N/A | N/A | ✅ | N/A |
| Web search | ✅ | ✅ | N/A | N/A | ✅ |
| Code execution / code interpreter | ✅ | N/A | N/A | N/A | ✅ |
| Computer use | N/A | ✅ | N/A | N/A | N/A |
| Extended thinking | N/A | ✅ | N/A | N/A | N/A |
| Prompt caching | N/A | ✅ | N/A | N/A | N/A |

Covered across the Passthrough Backlog folder + Cross-Cut Round 28: Passthrough Advanced Matrix (24 requests total).

Bedrock: passthrough is not supported by design. AWS SigV4 signing requires bifrost to sign the request with its own credentials, which fundamentally conflicts with byte-for-byte forwarding. Use the typed /bedrock/model/{modelId}/converse, /converse-stream, or /invoke routes instead — those go through bifrost's typed Bedrock provider with proper sigv4 handling.

Vertex: no passthrough variant. Google OAuth bearer tokens are rotated per-request and can't be bridged through a byte-for-byte forward.

## Coverage by transport route

| Route | What it tests |
| - | - |
| drop-in (native) | Provider-native shape via /openai, /anthropic, /bedrock, /genai. Most thorough coverage. |
| drop-in (umbrella) | SDK-umbrella shapes via /langchain, /litellm, /pydanticai, /cursor, /cohere. Smoke + vision matrix. |
| cross-model | Unified /v1/chat/completions with provider/model prefix. Tests Bifrost's translation layer. |
| modality | 8.3 – 8.5 exercise /v1/embeddings, /v1/audio/transcriptions, /v1/audio/speech, /v1/images/generations across providers + drop-ins. |
| passthrough | /*_passthrough/* byte-for-byte forwarding with auth-header strip + Bifrost key injection. |

## Known gaps that need external setup

These cells stay ❌ even after running because they require provider-side state the harness can't manufacture:

* OpenAI File Search — needs a real vs_* vector store ([PREVIEW]-tagged)
* OpenAI / Azure Audio Input — needs real base64 audio bytes ([PREVIEW]-tagged)
* OpenAI / Anthropic Batch creation — needs a real input file ID
* Gemini Cached Content reference — the lifecycle endpoints (create/list/retrieve/update/delete) work end-to-end; only the *referencing* tests (passing cachedContents/{id} to generateContent) need a pre-provisioned cache with 32k+ tokens of content (Gemini's minimum) ([PREVIEW]-tagged)
* Vertex Anthropic features in us-central1 — region-restricted unless GOOGLE_LOCATION=global
* Vertex preview-model deployments (Gemini-3.x, etc.) — [PREVIEW]-tagged; require account access
* Vertex-Anthropic URL document sources — Vertex doesn't accept URL document sources upstream; bifrost auto-fetches and inlines via inlineDocumentURLs for parity with direct Anthropic
* Azure preview deployments (o3 / gpt-4o-audio-preview / computer-use-preview) — [PREVIEW]-tagged; require deployment provisioning
* MCP toolset tests — [PREVIEW]-tagged; need a reachable MCP server

## Coverage report layout

When you run the harness, tmp/harness-failures.md is generated with three matrices:

1. Feature × Provider — every feature row × every provider column
2. Feature × Route — same features × drop-in / cross-model / passthrough
3. Per-(provider, model) — every distinct provider/model tuple, with the exact features each one exercised

Plus three "missing coverage" lists (per-provider, per-route, per-model) that surface gaps as a backlog.
