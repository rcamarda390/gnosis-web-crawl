---
title: "Test Harness Coverage: Vertex AI"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/test-harness-coverage.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Test Harness Coverage: Vertex AI."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-test-harness-coverage.md
  - by-subject/bifrost/providers/bifrost-providers-test-harness-coverage-2.md
  - by-subject/bifrost/providers/bifrost-providers-test-harness-coverage-4.md
---

# Test Harness Coverage

> Source: https://docs.getbifrost.ai/providers/test-harness-coverage.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Test Harness Coverage: Vertex AI.

## Vertex AI

| Feature | Status |
| - | - |
| Basic chat | ✅ |
| System message | ✅ |
| Multi-turn conversation | ✅ |
| Streaming (SSE) | ✅ |
| Sampling params (temperature / top\_p) | ✅ |
| Stop sequences | ✅ |
| Function calling | ✅ |
| Tool choice forced | ✅ |
| Parallel function calls (Gemini) | ✅ |
| Defer loading (Anthropic) | ✅ |
| Allowed callers (Anthropic) | ✅ |
| Tool search (Anthropic BM25) | ✅ |
| MCP toolset | ✅\* |
| Web search (basic / dynamic filtering / domain filter / user location) | ✅ |
| Web fetch | ✅ |
| Code execution | ✅ |
| Google search grounding | ✅ |
| Computer use (Anthropic) | ✅ |
| Text editor tool (Anthropic) | ✅ |
| Bash tool (Anthropic) | ✅ |
| Memory tool (Anthropic) | ✅ |
| Vision (image input) | ✅ |
| PDF input (URLs auto-fetched + inlined for Vertex-Anthropic) | ✅ |
| Audio input (Gemini) | ✅\* |
| Citations on document blocks | ✅ |
| Extended thinking (thinking.budget_tokens) | ✅ |
| Adaptive thinking | ✅ |
| Thinking budget (Gemini thinkingConfig) | ✅ |
| Interleaved thinking (Anthropic beta) | ✅ |
| Structured output (json_schema) | ✅ |
| Response MIME type (Gemini) | ✅ |
| Output config / effort (Anthropic) | ✅ |
| Prompt caching (ephemeral) | ✅ |
| Prompt caching (1-hour TTL) | ✅ |
| Cached contents lifecycle (POST/GET/PATCH/DELETE /v1/projects/.../cachedContents) | ❌ |
| anthropic-beta header passthrough | ✅ |
| Safety settings (Gemini) | ✅ |
| Context management / 1M context (Anthropic) | ✅ |
| Token counting | ✅ |
| Model Garden (Llama / Mistral) | ✅\* |

## Azure OpenAI

| Feature | Status |
| - | - |
| Basic chat | ✅ |
| System message | ✅ |
| Multi-turn conversation | ✅ |
| Streaming (SSE) | ✅ |
| Stop sequences | ✅ |
| Sampling params (temperature / top\_p) | ✅ |
| Logprobs / top\_logprobs | ❌ |
| Seed (deterministic outputs) | ❌ |
| Predicted outputs | ❌ |
| Function calling | ✅ |
| Tool choice forced | ✅ |
| Tool choice specific function | ❌ |
| Parallel tool calls | ✅ |
| Strict tool input | ❌ |
| Code interpreter (Responses preview) | ✅ |
| File search (Responses preview) | ✅\* |
| Vision (image input) | ✅ |
| Audio input (gpt-4o-audio-preview) | ✅\* |
| Reasoning effort (o3 deployment) | ✅\* |
| Structured output (json_schema) | ✅ |
| Response format JSON object | ❌ |
| Service tier (auto / flex / priority) | ✅ |
| Skills / container | ✅ |
| Azure On Your Data (azure_search) | ✅ |

Bifrost-side normalizations applied automatically (don't appear as separate rows):

* Vision URL images on Bedrock — fetched and inlined as base64 (Bedrock Converse only accepts inline bytes)
* PDF URL documents on Bedrock — same fetch+inline path
* PDF URL documents on Vertex Claude — same (Vertex-Anthropic doesn't accept URL document sources)
* Anthropic-style {type:"document",source:{...}} blocks on /v1/chat/completions — normalized to {type:"file",file:{...}} at JSON unmarshal so every provider's converter sees the same shape
