---
title: "v2.1.0: 🐙 Closed GitHub Issues (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.0: 🐙 Closed GitHub Issues (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-9.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-11.md
---

# v2.1.0

> Source: https://docs.getbifrost.ai/changelogs/v2.1.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.0: 🐙 Closed GitHub Issues (cont. 2).

## 🐙 Closed GitHub Issues (cont. 2)

* fix: map forced tool choice any to required on OpenAI Responses and Chat egress [@Atharva-Kanherkar](https://github.com/Atharva-Kanherkar)
* \[fix]: preserve max reasoning effort for GPT-6 Astra [@nettee](https://github.com/nettee)
* fix: give a Bedrock message a placeholder text block instead of a null content field when it has no text and no tool calls - BedrockMessage.Content has no omitempty, so a message with empty text and no tool calls (or an empty tool_calls array) serialized as content:null, which Converse rejects with "Member must not be null"
* \[fix]: marshal required nullable response fields as null [@PSR94](https://github.com/PSR94)
* fix: accept top-level arrays from OpenAI-compatible model APIs [@dani29](https://github.com/dani29)
* feat: add Baseten to Hugging Face inference provider discovery [@nicolastoulemont](https://github.com/nicolastoulemont)
* fix: strip the encrypted reasoning signature when the upstream reports the field as unsupported (e.g. Bedrock Converse replaying a Claude signature onto a non-Anthropic model after a mid-conversation model switch), extending the existing unverifiable-signature fail-soft
* fix: clear Anthropic raw-body passthrough based on the resolved provider and model pair, so non-Claude models on multi-family providers (Vertex, Azure, Bedrock Mantle) convert the request instead of passing the Anthropic payload through
* feat: optionally synthesize prompt-cache breakpoints for requests that carry none, so agentic clients that emit no cache markers (Codex and similar) stop paying the cache-write rate on every turn; off by default per provider via prompt_cache.auto_inject, with cache_control_injection_points for role/index targeting, and extended to translate the marker into prompt_cache_breakpoint plus explicit cache mode on the gpt-5.6 family

## 🐙 Closed GitHub Issues (cont. 3)

* fix: drop unsigned reasoning blocks from Bedrock Converse replays to Claude, which verifies the thinking signature and rejects a block without one in every serialisation; Nova and MiniMax keep receiving unsigned blocks with the field omitted. Gated on a new datasheet capability bedrock_requires_signed_reasoning with an Anthropic-family fallback
* fix: render reasoning the upstream actually returned on Bedrock Converse-shaped responses (/bedrock converse and the framework drop-ins that reuse it): a native Grok or OpenAI reasoning summary with no encrypted content was resolved through the request-direction redacted shape and silently dropped, so clients saw text only; the response direction now emits reasoningText for exposed text and keeps redactedContent for opaque blocks, while replays to Bedrock are unchanged [@akshaydeo](https://github.com/akshaydeo)
* feat: add Databricks as a first-class provider covering Model Serving and Unity AI Gateway with PAT or OAuth M2M auth, per-model parameter sanitization from datasheet capabilities, Claude reasoning translation, remote image inlining, Responses-to-chat fallback and surfaced upstream errors
* feat: add GitHub Copilot provider that mints installation tokens server-to-server from GitHub App credentials, with chat completions, Responses and list models
* feat: add virtual MCP server support, endpoint slugs for direct MCP servers, and config.json wiring for mcp.virtual_mcps
* feat: add the project governance dimension to request context, schemas and log payloads
* feat: settle per-request identity onto a grant at context conversion and rename AllowOnAllVirtualKeys to AllowByDefault with backward-compatible wire aliases
* feat: add allow_all_providers to virtual key schemas
