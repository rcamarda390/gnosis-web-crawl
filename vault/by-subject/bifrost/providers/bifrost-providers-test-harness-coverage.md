---
title: "Test Harness Coverage"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/test-harness-coverage.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Test Harness Coverage."
relates_to: ["bifrost-providers-test-harness-coverage-2"]
---

# Test Harness Coverage

> Source: https://docs.getbifrost.ai/providers/test-harness-coverage.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Test Harness Coverage.

> Per-provider matrix of features exercised by Bifrost's end-to-end Postman/newman test harness.

## Overview

Bifrost ships a comprehensive end-to-end test harness (`tests/e2e/api/collections/provider-harness.json`) that exercises every provider's translation surface. This page documents which features are covered for each provider, sourced from each upstream's official docs and verified against what's in the harness collection today.

**Total: 725 requests across 12 folders** covering native API, provider-native drop-in routes (`/openai`, `/anthropic`, `/bedrock`, `/genai`), umbrella SDK drop-in shapes (`/langchain`, `/litellm`, `/pydanticai`, `/cursor`, `/cohere`), cross-model routing, passthrough endpoints, an endpoint × provider × modality matrix (chat / embeddings / audio / images), feature variations, and explicit backlog coverage.

**`[PREVIEW]` tag**: 25 requests prefixed `[PREVIEW]` are gated behind `INCLUDE_PREVIEW=1` (default-skipped) because they target account/region-scoped resources (preview-model deployments, vector stores, cached content references, MCP servers, audio-capable deployments) that the harness can't provision in arbitrary environments. Run `make run-provider-harness-test INCLUDE_PREVIEW=1` to include them.

Run it with:

```bash theme={null}
make run-provider-harness-test
```

Output:

* `tmp/newman-report.html` — rich HTML report
* `tmp/harness-failures.md` — categorized failures + coverage matrices
* Interactive viewer at `http://localhost:8090` with Resend + Copy curl

## Status legend

* `✅` — exercised by the harness, expected to pass against a properly-configured upstream
* `✅*` — exercised, but needs an environment-side resource the harness can't manufacture (vector store, cached content reference, real audio bytes, MCP server, preview deployment, etc.). These rows are typically `[PREVIEW]`-tagged in the collection so they default-skip; opt in with `make run-provider-harness-test INCLUDE_PREVIEW=1`
* `❌` — provider supports this feature but the harness doesn't yet exercise it (gap; PRs welcome)

Features a provider doesn't natively support are simply omitted from that provider's table — there's no `N/A` row, since each table only lists features within that provider's own API surface.

## OpenAI

| Feature | Status |
| - | - |
| Basic chat | ✅ |
| System message | ✅ |
| Multi-turn conversation | ✅ |
| Streaming (SSE) | ✅ |
| Stop sequences | ✅ |
| Sampling params (temperature / top\_p) | ✅ |
| Logprobs / top\_logprobs | ✅ |
| Seed (deterministic outputs) | ✅ |
| Predicted outputs | ✅ |
| Function calling (custom tool) | ✅ |
| Tool choice forced (`required`) | ✅ |
| Tool choice specific function | ✅ |
| Parallel tool calls | ✅ |
| Strict tool input | ✅ |
| MCP toolset | ✅\* |
| Web search (basic) | ✅ |
| Code interpreter (Responses API) | ✅ |
| File search (vector store) | ✅\* |
| Computer use (Responses API) | ✅\* |
| Vision (image input) | ✅ |
| PDF input | ✅\* |
| Audio input | ✅\* |
| Reasoning effort (`reasoning_effort`) | ✅ |
| Reasoning summary (Responses API) | ✅ |
| Structured output (`json_schema`) | ✅ |
| Response format JSON object | ✅ |
| Prompt caching (ephemeral) | ✅ |
| Stream options w/ usage | ✅ |
| Service tier (`auto` / `flex` / `priority`) | ✅ |
| Background mode (Responses async) | ✅ |
| Truncation strategy (`auto`) | ✅ |
| Include array (Responses) | ✅ |
| Custom tool (Responses) | ✅ |
| Skills / container | ✅ |
| Token counting (`/v1/responses/input_tokens`) | ✅ |
| Batch API (create / list) | ✅ |
| Files API (list) | ✅ |
| Models list | ✅ |
