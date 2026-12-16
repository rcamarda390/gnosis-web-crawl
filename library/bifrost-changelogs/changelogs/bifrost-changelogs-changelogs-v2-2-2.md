---
title: "v2.2.2"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.2.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.2."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-2-2.md
---

# v2.2.2

> Source: https://docs.getbifrost.ai/changelogs/v2.2.2.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.2.

> v2.2.2 changelog - 2026-09-23

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.2.2
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.2.2
> docker run -p 8080:8080 maximhq/bifrost:v2.2.2
> ```

Bifrost(HTTP)

2.2.2

## ✨ Features

* Typesafe Provider and Decisions API - New typesafe provider, /v1/decisions endpoint and /typesafe integration. Providers without native decision support now answer decision requests through forced tool-calling on their chat model, whether used as the primary or as a fallback. Probabilities are normalized to sum to exactly 1 and the chosen option must be the most likely one. Decision requests are priced from the datasheet and logged with their answers
* Provider-Level Session Affinity - A session (from x-bf-session-id or the session header that Claude Code, Codex CLI or OpenCode already send) stays on the provider and key that last served it. Affinity only reorders the chain routing built and never restores a provider routing excluded. The logs UI shows it as a routing engine
* Claude Opus 5.5 Support - Computer use sends computer_toolset_20260801 on the Anthropic API and Vertex, while Bedrock and Azure keep computer_20251124. toolset_name is carried on both halves of each call/result pair across typed, raw passthrough and streaming paths. Disabled thinking and forced tool choice are rejected for Opus 5.5+, and the datasheet supports_reasoning_disable field can override this
* Claude Code Auto-Mode Safeguards Passthrough - safeguards and safeguard_results are forwarded byte-for-byte on requests, responses and stream events to the direct Anthropic provider and stripped on every other provider. The dangerous-tool-use and auto-mode-classifier betas are gated the same way. Unknown Anthropic SSE events are forwarded raw on the Anthropic passthrough

## 🐞 Fixed

* Kimi and DeepSeek with Claude Code - Tool-schema regex patterns are rewritten (\0 to \x00, lookaround assertions stripped) for Moonshot and DeepSeek models only. kimi-k3 on Bedrock no longer returns an empty stream, and every other model gets byte-identical schemas
* Anthropic Billing Header Leak - Claude Code's x-anthropic-billing-header system block is removed at Messages ingress and restored only for Anthropic-family attempts, including fallbacks and alias targets, so it no longer pollutes GPT or Gemini prompts
* MCP Egress Proxy - MCP HTTP/SSE connections honor HTTP_PROXY, HTTPS_PROXY and NO_PROXY again (broken since core v1.8.5). Link-local and unspecified destinations are refused before the proxy is dialed
* OpenAI computer Tool - The bare {"type":"computer"} tool is no longer rewritten to computer_use_preview, which fixes computer use on GPT-6 Astra and GPT-5.6 (thanks [@abhishekgahlot2](https://github.com/abhishekgahlot2)!)
* Streaming Memory Leaks - The request context is cancelled on every stream exit path, not only on write errors, which stops leaked disconnect watchers from pinning request contexts. StripEmptyThinkingBlocks rewrites the body once instead of once per block, and Anthropic beta-header gating no longer decodes the full request body
* Bedrock cachePoint Leak - Bedrock cachePoint markers are stripped copy-on-write for non-Bedrock providers and kept for Bedrock fallbacks. The compat plugin no longer mutates the shared request. Nova reasoning signatures are stripped on the wire only
* Bedrock Empty JSON Keys - Tool results containing an empty-string object key (such as Cursor's list_directory) are sent as text, so Converse no longer rejects them
* Bedrock cache\_control on String Content - InvokeModel keeps every cache_control when any message's content is a plain string (thanks [@basil-k-aji-dev](https://github.com/basil-k-aji-dev)!)
