---
title: "v2.7.0: ✨ Features (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.7.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.7.0: ✨ Features (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0-3.md
---

# v2.7.0

> Source: https://docs.getbifrost.ai/changelogs/v2.7.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.7.0: ✨ Features (cont. 2).

## ✨ Features (cont. 2)

* OpenAI Access Programs - Responses requests accept access_programs (Daybreak) on HTTP and WebSocket, forwarded to OpenAI only, and the program that served the request is returned
* Vertex Batch Embeddings - Vertex Gemini embedding models accept more than one input per request through :batchEmbedContents
* Bedrock Credential Caching - A Bedrock key with no static credentials loads the AWS default credential chain once per region instead of on every request

## 🐞 Fixed

* Root-Level Union Tool Schemas - MCP tools whose input schema is a root-level oneOf, anyOf or allOf keep their parameters through discovery and /mcp listing. Each provider gets the union or one merged object, depending on what the model accepts (supports_root_schema_composition in the datasheet)
* Bedrock Document Blocks - /bedrock InvokeModel forwards Anthropic document blocks, including URL sources, and returns a 4xx for input it cannot forward instead of dropping it
* Bedrock Tool Results - The /bedrock invoke and Converse routes carry every member of a tool result, including images and documents, instead of only the first text or JSON member
* Bedrock Reasoning-Only Responses - A Converse response cut off at max_tokens while the model is still reasoning returns the reasoning block instead of an empty message
* Bedrock Grok Reasoning Replay - Signed reasoning from Grok models on Bedrock is replayed on later turns
* OpenRouter Reasoning Details - reasoning_details (signed thinking and redacted blocks) are replayed on assistant messages sent to OpenRouter, so Claude no longer re-reasons on every tool-call turn
* OpenRouter prompt\_cache\_options - OpenRouter Responses requests send prompt_cache_options only with mode explicit
* Anthropic Signed Thinking Blocks - Signed thinking blocks with empty text (thinking.display: "omitted") are kept on multi-turn requests
* Claude Code Reasoning Retry - The strip-and-retry for a refused foreign redacted_thinking block now runs on /anthropic/v1/messages for Claude Code
* Advisor Tool Aliases - An Anthropic advisor tool's model is resolved through the key's aliases, like the request model
* Codex Replayed Function Calls - summary is sent only on reasoning items, so replayed function_call items with encrypted_content are accepted by OpenAI
* OpenAI Image Edits by URL - Image edits that reference an input image by URL work on OpenAI and Azure
