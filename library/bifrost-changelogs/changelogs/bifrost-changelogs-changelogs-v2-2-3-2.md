---
title: "v2.2.3: 🗄️ Database Migrations"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.3.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.3: 🗄️ Database Migrations."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-3.md
---

# v2.2.3

> Source: https://docs.getbifrost.ai/changelogs/v2.2.3.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.3: 🗄️ Database Migrations.

## 🗄️ Database Migrations

* No new database migrations in this release.

Core

1.10.2

* feat: pinned provider keys on routing fallbacks via key\_id on each fallback
* feat: forward OpenAI async tools, output\_schema and tunnel\_id on Responses, stripping async for unsupported models with a SupportsAsyncTools datasheet override
* feat: prompt-cache breakpoints for the GPT-6 family with a SupportsPromptCacheBreakpoint datasheet override
* feat: reasoning effort none for gpt-6-sol and gpt-6-luna
* fix: strip unsupported temperature, top\_logprobs and logprobs alongside top\_p for OpenAI reasoning models, and count an omitted effort as none only for models that default to no reasoning
* fix: Responses wire shapes for structured MCP tool errors, object-form conversation, array-form MCP allowed\_tools, approval\_request\_id and in/nin file search filters
  \[!WARNING] Go SDK callers: ResponsesMCPApprovalResponse.ApprovalResponseID is now ApprovalRequestID, the message type is now mcp_approval_response, and ResponsesToolMessage.Error and ResponsesParameters.Conversation are now union types, where they used to be *string.
* fix: keep cache\_control breakpoints for Anthropic models routed through OpenRouter
* fix: move routing key pins with their provider when session affinity reorders the chain
* fix: match session affinity routes on provider and model together, and drop bindings the request followed into a failure
* fix: merge multiple system and developer messages for Databricks-hosted Gemini models
* fix: treat Bedrock's cross-account or cross-model encrypted reasoning rejection as recoverable and retry without it
* fix: decision emulation uses tool\_choice auto for gpt-oss on Bedrock Mantle, and recovers leaked parameter tags with surrounding whitespace
* fix: report Gemini transcription usage even when the transcript is empty

Framework

1.7.4

## 🗄️ Database Migrations (cont. 1)

* feat: RoutingFallback type accepting the legacy provider/model string or an object with a pinned key\_id or provider\_key\_name
* fix: keep a routing rule's stored enabled value when an update or config sync omits it
* fix: deep copy the async flag and union tool error in streaming Responses messages
* chore: upgraded core to v1.10.2

compat

0.3.3

* chore: upgraded core to v1.10.2 and framework to v1.7.4

governance

1.8.3

* chore: upgraded core to v1.10.2 and framework to v1.7.4

jsonparser

1.6.6

* chore: upgraded core to v1.10.2 and framework to v1.7.4

logging

1.8.3

* chore: upgraded core to v1.10.2 and framework to v1.7.4

maxim

1.7.6

* chore: upgraded core to v1.10.2 and framework to v1.7.4

mocker

1.6.6

* chore: upgraded core to v1.10.2 and framework to v1.7.4

modelcatalogresolver

1.1.6

* chore: upgraded core to v1.10.2 and framework to v1.7.4

otel

1.5.6

* chore: upgraded core to v1.10.2 and framework to v1.7.4

prompts

1.1.6

* chore: upgraded core to v1.10.2 and framework to v1.7.4

routing

1.1.3

* feat: honor pinned provider keys on routing-rule fallbacks
* chore: upgraded core to v1.10.2 and framework to v1.7.4

semanticcache

1.6.6

* fix: read both string and object forms of conversation for cache metadata
* chore: upgraded core to v1.10.2 and framework to v1.7.4

telemetry

1.8.2

* fix: persist user\_labels\_enabled with the telemetry config
* chore: upgraded core to v1.10.2 and framework to v1.7.4
