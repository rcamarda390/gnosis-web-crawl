---
title: "Test Harness Coverage: Anthropic"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/test-harness-coverage.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Test Harness Coverage: Anthropic."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-test-harness-coverage.md
  - by-subject/bifrost/providers/bifrost-providers-test-harness-coverage-3.md
---

# Test Harness Coverage

> Source: https://docs.getbifrost.ai/providers/test-harness-coverage.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Test Harness Coverage: Anthropic.

## Anthropic

| Feature | Status |
| - | - |
| Basic chat | ✅ |
| System message | ✅ |
| Multi-turn conversation | ✅ |
| Streaming (SSE) | ✅ |
| Stop sequences | ✅ |
| Function calling (custom tool) | ✅ |
| Tool choice forced (any) | ✅ |
| Tool choice specific function | ✅ |
| Parallel tool calls | ✅ |
| Strict tool input | ✅ |
| Tool input examples | ✅ |
| Defer loading | ✅ |
| Allowed callers | ✅ |
| Eager input streaming | ✅ |
| Tool search (BM25 / regex) | ✅ |
| MCP toolset | ✅\* |
| Web search (basic / dynamic filtering / domain filter / user location) | ✅ |
| Web fetch | ✅ |
| Code execution | ✅ |
| Computer use | ✅ |
| Text editor tool | ✅ |
| Bash tool | ✅ |
| Memory tool | ✅ |
| Vision (image input) | ✅ |
| PDF input (URL or base64 source) | ✅ |
| Citations on document blocks | ✅ |
| Extended thinking (thinking.budget_tokens) | ✅ |
| Adaptive thinking (thinking.adaptive) | ✅ |
| Interleaved thinking (beta) | ✅ |
| Structured output (json_schema) | ✅ |
| Output config / effort | ✅ |
| Prompt caching (ephemeral) | ✅ |
| Prompt caching (1-hour TTL) | ✅ |
| Service tier | ✅ |
| anthropic-beta header | ✅ |
| Skills / container | ✅ |
| Context management / 1M context | ✅ |
| Compaction beta | ✅ |
| Token-efficient tools beta | ✅ |
| Fine-grained tool streaming | ✅ |
| Fast mode (Opus 4.6) | ✅\* |
| Redact thinking beta | ✅ |
| Token counting (/v1/messages/count_tokens) | ✅ |
| Batch API (create / list) | ✅ |
| Files API (list) | ✅ |
| Models list | ✅ |

## Bedrock

| Feature | Status |
| - | - |
| Basic chat | ✅ |
| System message | ✅ |
| Multi-turn conversation | ✅ |
| Streaming (SSE / AWS event-stream) | ✅ |
| Stop sequences | ✅ |
| Sampling params (temperature OR top\_p, not both on Anthropic models) | ✅ |
| Function calling | ✅ |
| Tool choice forced | ✅ |
| Tool choice specific function | ✅ |
| Parallel tool calls | ✅ |
| MCP toolset | ✅ |
| Web search (basic / dynamic filtering / domain filter / user location) | ✅ |
| Web fetch | ✅ |
| Code execution | ✅ |
| Computer use | ✅ |
| Text editor tool | ✅ |
| Bash tool | ✅ |
| Memory tool | ✅ |
| Vision (image; URLs auto-fetched + inlined by Bifrost) | ✅ |
| PDF input (URLs auto-fetched + inlined) | ✅ |
| Citations on document blocks | ✅ |
| Extended thinking (thinking.budget_tokens) | ✅ |
| Adaptive thinking (Opus 4.7 via /v1/chat) | ✅ |
| Interleaved thinking (beta) | ✅ |
| Structured output (json_schema via tool-mode workaround) | ✅ |
| Output config / effort | ✅ |
| Prompt caching (ephemeral) | ✅ |
| Prompt caching (1-hour TTL) | ✅ |
| anthropic-beta header passthrough | ✅ |
| Context management / 1M context | ✅ |
| Service tier (auto) | ✅ |
| Performance config (latency: optimized) | ✅ |
| Request metadata | ✅ |
| Cross-region inference (global. prefix) | ✅ |
| Cross-region inference (us. prefix) | ✅ |
| Native Converse (/bedrock/model/{m}/converse) | ✅ |
| Native InvokeModel (/bedrock/model/{m}/invoke) | ✅ |
| Model invocation jobs (Batch API equivalent) | ✅ |
| Batch API | ✅ |

## Gemini (Google AI Studio)

| Feature | Status |
| - | - |
| Basic chat | ✅ |
| System message | ✅ |
| Multi-turn conversation | ✅ |
| Streaming (SSE) | ✅ |
| Stop sequences | ✅ |
| Sampling params (temperature / top\_p / top\_k) | ✅ |
| Presence + frequency penalty | ✅ |
| Logprobs | ✅ |
| Function calling | ✅ |
| Tool choice forced (any) | ✅ |
| Tool choice specific function | ✅ |
| Parallel tool calls | ✅ |
| Web search (basic) | ✅ |
| Code execution | ✅ |
| URL context tool | ✅ |
| Google search grounding | ✅ |
| Vision (image input) | ✅ |
| PDF input | ✅\* |
| Audio input | ✅ |
| YouTube URL input | ✅ |
| Thinking budget (thinkingConfig) | ✅ |
| Structured output (json_schema) | ✅ |
| Response MIME type | ✅ |
| Prompt caching (implicit, via cached content) | ✅ |
| Cached content reference (cachedContent: "cachedContents/{id}") | ✅\* |
| Cached contents lifecycle (POST/GET/PATCH/DELETE /v1beta/cachedContents) | ❌ |
| Cached contents list (GET /v1beta/cachedContents) | ✅ |
| Safety settings | ✅ |
| Token counting (:countTokens) | ✅ |
| Files API (list) | ✅ |
| Models list | ✅ |
