---
title: "v2.8.0: 🗄️ Database Migrations"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.8.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.8.0: 🗄️ Database Migrations."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-8-0.md
---

# v2.8.0

> Source: https://docs.getbifrost.ai/changelogs/v2.8.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.8.0: 🗄️ Database Migrations.

## 🗄️ Database Migrations

* add\_warp\_virtual\_key\_id\_column - Adds a nullable virtual_key_id column to the Warp config table. Reversible: rolls back cleanly by dropping the added column.
* add\_client\_config\_mcp\_oauth\_client\_identity\_columns - Adds mcp_oauth_client_name, mcp_oauth_client_uri and mcp_oauth_logo_uri to config_client. Reversible: rolls back cleanly by dropping the three added columns.

Core

1.18.0

* feat: Responses API for OpenAI models on Vertex's openai publisher (GPT-6 and later): create, stream, retrieve, delete and compact
* feat: virtual\_key\_id on the Warp config schema for callers with no user identity
* fix: retry once with thinking.block\_binding drop\_block when a thinking block is refused as bound to a different conversation (Anthropic and Bedrock)
* fix: reuse upstream HTTP keep-alive connections across Anthropic and OpenAI SSE streams (thanks [@gordon-to](https://github.com/gordon-to)!)
* fix: mirror x-mcp-header params into Mcp-Param-\* headers on MCP 2026-07-28 tool calls (thanks [@aloneangel45](https://github.com/aloneangel45)!)
* fix: trim trailing unsigned or orphaned reasoning items and flush pending function responses when resuming interrupted Gemini responses
* fix: send Gemini streamed function call arguments in one delta and keep item ids short
* fix: withhold deferred tools on Gemini generateContent until a client tool search loads them
* fix: bound recursive tool schemas for Vertex Gemini
* fix: bound Anthropic Responses item ids to 64 characters for OpenAI replay
* fix: refetch saved agent cards with their stored credentials
* chore: updated mcp-go to the latest fork tag

Framework

1.15.0

## 🗄️ Database Migrations (cont. 1)

* feat: pgvector vector store backend
* feat: group model rankings and the model histogram by model across providers (model\_group\_by)
* feat: editable client name, client URL and logo URL for MCP OAuth Client ID Metadata Documents and dynamic client registration
* feat: Warp virtual key for callers with no user identity
* feat: virtual key list accepts an ID filter and can skip relation preloads
* fix: send an audience on client\_credentials token requests for Auth0
* chore: upgraded core to v1.18.0 and updated mcp-go to the latest fork tag

compat

0.5.9

* chore: upgraded core to v1.18.0 and framework to v1.15.0

governance

1.12.5

* fix: declare policy\_access\_denied on the credential-required refusal
* chore: upgraded core to v1.18.0 and framework to v1.15.0

jsonparser

1.6.20

* chore: upgraded core to v1.18.0 and framework to v1.15.0

logging

1.13.1

* fix: reload custom user agent mappings on every node
* chore: upgraded core to v1.18.0 and framework to v1.15.0

maxim

1.7.20

* chore: upgraded core to v1.18.0 and framework to v1.15.0

mocker

1.6.20

* chore: upgraded core to v1.18.0 and framework to v1.15.0

modelcatalogresolver

1.1.20

* chore: upgraded core to v1.18.0 and framework to v1.15.0

otel

1.6.10

* chore: upgraded core to v1.18.0 and framework to v1.15.0

prompts

1.1.20

* chore: upgraded core to v1.18.0 and framework to v1.15.0

routing

1.4.2

* fix: classify Claude Code side requests without changing the agent's complexity tier state
* chore: upgraded core to v1.18.0 and framework to v1.15.0

semanticcache

1.7.10

* chore: upgraded core to v1.18.0 and framework to v1.15.0

telemetry

1.9.10

* chore: upgraded core to v1.18.0 and framework to v1.15.0
