---
title: "v2.2.4: 🐞 Fixed (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.4.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.4: 🐞 Fixed (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-4.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-4-3.md
---

# v2.2.4

> Source: https://docs.getbifrost.ai/changelogs/v2.2.4.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.4: 🐞 Fixed (cont. 1).

## 🐞 Fixed (cont. 1)

* Gemini Thought Signatures on Images and Files - A thought signature on an inline image or file part stays on that content block and round-trips back to Gemini, instead of being dropped or emitted as a separate reasoning item
* Governance Resets During Startup - Startup resets and the periodic reset worker now run only after governance state is fully hydrated, and team-owned budgets and rate limits keep the team's calendar alignment after a restart, so calendar-aligned limits are no longer reset on a creation-anchored boundary
* Model Histogram Unnamed Series - Rows without a model, such as list\_models, file and batch operations, are excluded from the model histogram
* Ungoverned Virtual Key Creation - A user without an access profile no longer sees locked governance fields when creating a virtual key. The form locks only when a profile actually governs, and a failed policy lookup shows a warning with a retry instead of locking

## 🗄️ Database Migrations

* No new database migrations in this release.

## 🐙 Closed GitHub Issues

* [#7538](https://github.com/maximhq/bifrost/issues/7538) - Routing-rule fallbacks are dropped after restart in v2.2.3 (still listed by the API)
* [#7649](https://github.com/maximhq/bifrost/issues/7649) - Bedrock provider drops extended-thinking token count (output_tokens_details.thinking_tokens) that AWS returns

Core

1.11.0

* feat: reasoning.type "between\_tools" on chat and Responses requests, forwarded as Anthropic thinking.type on Anthropic and Bedrock with the caller's effort passed independently, downgraded to disabled or omitted on models without it, with a SupportsBetweenToolsThinking datasheet override
* feat: Bedrock invoke ingress serves Anthropic thinking requests through InvokeModel and reports usage.output\_tokens\_details.thinking\_tokens in unary and streaming responses
* fix: the encrypted reasoning fail-soft retry fires on any 400 that names a reasoning token by family word instead of per-provider verdict phrasing, and strips Gemini and Vertex thought signatures carried in *ts* call ids
* fix: OpenRouter errors surface the upstream provider's own message from error.metadata.raw instead of the generic "Provider returned error"
* fix: Anthropic and Gemini Responses turns cut off by max\_output\_tokens or a refusal report status incomplete with incomplete\_details, terminate streams with response.incomplete and mark the last output item incomplete; Gemini streams ending without a finish reason no longer read as a clean stop
* fix: file\_data sent as bare base64 with a file\_type is folded into a data URL for OpenAI-shaped providers, which rejected the bare payload
* fix: OpenAI Responses drops a function\_call input item id that does not begin with fc so Gemini streaming histories replay cleanly; call\_id is kept
* fix: Gemini thought signatures on inline image and file parts stay on the content block and round-trip back to Gemini

Framework

1.7.5
