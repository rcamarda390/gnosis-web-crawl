---
title: "Databricks"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/databricks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Databricks."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks-2.md
---

# Databricks

> Source: https://docs.getbifrost.ai/providers/supported-providers/databricks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Databricks.

> Databricks Model Serving (Foundation Model APIs) and Unity AI Gateway model services - chat, streaming, embeddings, Responses API, PAT and OAuth M2M authentication

## Overview

Databricks serves foundation models through two surfaces, both reachable under your workspace host and both OpenAI-compatible on the wire. Bifrost's databricks provider covers both behind one provider, so you configure a workspace once and address models by name.

| Surface | Base path | Model name looks like | What it covers |
| - | - | - | - |
| Model Serving (Foundation Model APIs) | /serving-endpoints | databricks-claude-sonnet-4-5 | Every pay-per-token endpoint and provisioned-throughput endpoint |
| Unity AI Gateway (model services) | /ai-gateway/mlflow/v1 | system.ai.claude-sonnet-4-5 or <catalog>.<schema>.<service> | Ready-to-use system.ai models and user-created Unity Catalog model services, governed by Unity Catalog |

Key characteristics:

* One provider, two surfaces - the surface is chosen per request, by model name or by an explicit setting
* OpenAI-compatible - Bifrost uses its shared OpenAI converters, so tool calling, structured outputs and streaming work unchanged
* Responses API - works on every endpoint, so coding agents (Claude Code, Cursor, Codex CLI) work through Bifrost; served natively where the endpoint supports it and emulated through Chat Completions elsewhere
* Reasoning on Claude - a reasoning_effort or reasoning budget is translated to the thinking object Claude endpoints take, and the reasoning they return is surfaced on the standard reasoning fields
* Remote images - http(s) image URLs are fetched and inlined, since Claude endpoints on Databricks accept only inline image data
* Two auth methods - a personal access token, or OAuth machine-to-machine with a service principal (Databricks' production recommendation)
* Governance tags - optionally forward Bifrost virtual key / team / customer names to Databricks usage tracking

## Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | <base>/chat/completions |
| Responses API | ✅ | ✅ | /serving-endpoints/responses where the endpoint supports it; emulated via chat everywhere else |
| Embeddings | ✅ | - | <base>/embeddings |
| List Models | ✅ | - | Served from Bifrost's model catalog; no workspace API is called |
| Decisions | ✅ | - | /api/2.0/ai-functions/ai-decide (ai_decide), /ai-gateway/typesafe/v1/systemone (System One models such as OpenJev and TypeSafe AI Jev) |
| Text Completions | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |
| Speech (TTS) / Transcriptions (STT) | ❌ | ❌ | - |
| Batch / Files | ❌ | ❌ | - |

> [!NOTE]
>
> Custom MLflow models served at /serving-endpoints/{name}/invocations take a per-model input schema rather than a canonical chat or embedding request, so they are outside this provider's scope. Use a [custom provider](by-subject/bifrost/providers/bifrost-providers-custom-providers.md) with a request path override for those.

## Prerequisites

1. A Databricks workspace. Its URL looks like https://dbc-1234abcd-5678.cloud.databricks.com (AWS), https://adb-1234567890.azuredatabricks.net (Azure), or https://1234567890.gcp.databricks.com (GCP).
2. Credentials, either:
   * a personal access token, from Settings > Developer > Access tokens; or
   * an OAuth M2M service principal client ID and secret, from Settings > Identity and access > Service principals. Databricks recommends this for production.
3. Access to at least one model:
   * Model Serving: pay-per-token endpoints are preconfigured in most workspaces; availability varies by region.
   * Unity AI Gateway: every account user can query system.ai models with no setup. Querying a user-created model service needs USE CATALOG, USE SCHEMA and EXECUTE on it.
