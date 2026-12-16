---
title: "v2.2.1: 🐞 Fixed (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.1: 🐞 Fixed (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-3.md
---

# v2.2.1

> Source: https://docs.getbifrost.ai/changelogs/v2.2.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.1: 🐞 Fixed (cont. 1).

## 🐞 Fixed (cont. 1)

* Claude Code Thread Continuations Failed Behind Key Rotation - Claude Code's server-side conversation threads are bound to the upstream account that creates them, and Bifrost's per-request key selection, retries and fallbacks cannot keep a continuation on that account, so thread: {"type": "continue"} requests failed with thread_not_found (about half the time on a two-key config). The Anthropic integration now declares itself stateless: continuations are refused before the provider call with a 400 whose details.error_code is thread_unsupported_request, which makes the client resend the turn in full and stop sending the thread field for the rest of the session, and the provider raw-body path strips thread from create requests so no orphaned thread state accumulates upstream. Token counting is never refused
* Gemini Flash-Lite Minimal Thinking Promoted to Low - Normalized gemini-3.1-flash-lite requests silently promoted minimal thinking to low on both Gemini and Vertex; the text model's four supported levels are now registered, preserving the image variant's separate restrictions (thanks [@Javtor](https://github.com/Javtor)!)
* Config.json Virtual Key Limits Broke Under UI Edits - VK rate limits and budgets created via the config.json standalone-limits flow and then edited through the UI produced duplicate, conflicting ownership records (standalone budgets owned directly by the VK, plus orphaned UUID rate-limit rows created by the UI). Migration migrate_vk_standalone_limits_to_model_configs consolidates ownership into VK-scoped model configs while preserving usage counters, and the write paths stop creating the divergent rows
* Bedrock Service Tier Rejections - Service tier forwarding for Bedrock (Converse and Mantle paths) sent whatever tier was requested; it is now gated on explicit model capability metadata, failing closed when none exists, so models that do not support the requested tier stop rejecting the request

## 🐞 Fixed (cont. 2)

* Anthropic Root-Level Tool Schema Compositions - Anthropic rejects oneOf/anyOf/allOf at the root of a tool's input_schema but accepts them inside properties; root-level compositions are now rewritten into a flat object schema before dispatch, unblocking tools like Codex's automation_update
* GenAI Streaming TTS - Speech stream chunks routed through the /genai integration had no converter registered; ToGeminiSpeechStreamResponse now serves streaming TTS, and the streaming router returns a clean error instead of panicking when any stream converter is missing
* xAI Usage and Cost - xAI reports visible and reasoning completion tokens separately; completion_tokens now folds reasoning in so prompt_tokens + completion_tokens = total_tokens holds, and streaming cost normalization preserves xAI's authoritative cost_in_usd_ticks to the terminal usage chunk instead of falling back to catalog pricing
* OpenAI-Only search_content_types Forwarded Everywhere - search_content_types on web_search tools is an OpenAI-specific extension; it is now gated behind a per-provider capability check so Bedrock and other OpenAI-compatible backends receive a clean web_search tool without the field
* Claude Code diagnostics Field Rejected by Non-Native Providers - Claude Code sends diagnostics.previous_message_id on every request; on the typed-sanitizer path Bedrock, Vertex and Azure returned 400 diagnostics: Extra inputs are not permitted. The field is stripped for providers that do not support it
* Unreadable Bedrock Error Logs - AWS returns errors in a flat {"message": ..., "__type": ...} shape the shared Anthropic/OpenAI parsers never looked at, so Bedrock errors were logged with no human-readable reason; the root-level message now seeds BifrostError, and the logs UI falls back to showing the raw provider error body when no message could be extracted
