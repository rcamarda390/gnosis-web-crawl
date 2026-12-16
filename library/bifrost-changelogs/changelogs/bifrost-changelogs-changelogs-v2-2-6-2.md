---
title: "v2.2.6: ✨ Features (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.6.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.6: ✨ Features (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-6.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-6-3.md
---

# v2.2.6

> Source: https://docs.getbifrost.ai/changelogs/v2.2.6.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.6: ✨ Features (cont. 2).

## ✨ Features (cont. 2)

* Compat: Clamp Over-Limit Output Tokens - With should_convert_params on (UI: Convert Unsupported Param Values, or x-bf-compat: ["should_convert_params"]), a max_output_tokens, max_completion_tokens or max_tokens above the model's max_output_tokens in the model catalog is lowered to that limit instead of being rejected by the provider. This works for every provider whose model has a limit in the catalog. A thinking budget at or above the lowered cap is moved just below it. Values are never raised, and models with no catalog limit are left alone. Each change is logged as a warning on the request. The setting did nothing before this release. A config.json whose client_config has no compat block turns it on by default
* Datasheet Control for Per-Message Effort - Per-message effort support can now be set per provider and model with the datasheet field supports_mid_conversation_output_config, so a surface that ships the feature can be enabled without a release. With no datasheet value the current behaviour applies (Anthropic direct on Fable 5.1, Opus 5+ and Sonnet 5.5). On a provider other than Anthropic, also allow the beta header with beta_header_overrides: {"mid-conversation-output-config-": true} in that provider's network config
* Per-Message Effort Override - A per-turn effort override sent as an effort-only system message ({"role":"system","content":[],"output_config":{"effort":"low"}}) now reaches Anthropic instead of being dropped, with the mid-conversation-output-config-2026-07-01 beta added. Models without per-turn effort, and OpenAI-shaped providers, drop it instead of returning an error

## ✨ Features (cont. 3)

* Claude Code Per-Message Effort on Vertex and Other Cloud Surfaces - Claude Code requests to Opus 5.5, Fable 5.1 and Sonnet 5.5 on Vertex no longer fail with messages.1.output_config: Extra inputs are not permitted. The per-message output_config is now removed for every provider and model without per-message effort (Vertex, Bedrock, Bedrock Mantle, Azure, DeepSeek, Fireworks, vLLM, SGL). The system message text and the top-level effort are kept

## 🐞 Fixed

* Claude Tool-Call Argument Streaming on Bedrock and Vertex - Claude tool arguments now stream incrementally, so a long Write call no longer arrives as one burst after minutes of silence and Claude Code no longer aborts with "Stream idle timeout". eager_input_streaming defaults on for custom tools that leave it unset (every Claude model on Vertex; Sonnet 4.6, Sonnet 5+, Opus 4.7+ and Fable on Bedrock). An explicit false is kept. Converse carries fine-grained-tool-streaming-2025-05-14 in additionalModelRequestFields
* Tool-Result Cache Markers for gpt-5.6+ - Anthropic cache_control markers on tool results (as Claude Code sends them) now become prompt_cache_breakpoint on both Chat Completions and Responses for gpt-5.6+ on OpenAI, Azure, Bedrock and Bedrock Mantle, so caching keeps advancing past the first tool turn. Responses also marks input_image and input_file parts. At most four breakpoints are kept, the latest ones
* Handler Panic Recovery - A panic in a request handler now returns a 500 and logs a server-side stack trace instead of crashing the process
* Secret Redaction in Config Responses - Env and vault-resolved values in provider alias configs (region, project ID, Azure endpoint, Vertex project, Bedrock inference profile ARN) and in Bedrock endpoint overrides are now masked in management API responses
* Admin Password Autofill - The Security page's admin fields carry autoComplete="username" and "new-password", so password managers no longer fill a saved host password into the new admin's password field
