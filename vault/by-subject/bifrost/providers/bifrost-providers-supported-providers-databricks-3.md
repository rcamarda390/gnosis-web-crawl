---
title: "Databricks: Choosing a surface"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/databricks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Databricks: Choosing a surface."
relates_to: ["bifrost-providers-supported-providers-databricks", "bifrost-providers-supported-providers-databricks-2", "bifrost-providers-supported-providers-databricks-4"]
---

# Databricks

> Source: https://docs.getbifrost.ai/providers/supported-providers/databricks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Databricks: Choosing a surface.

## Choosing a surface

With `api_format: "auto"` (the default) the model name decides:

* A catalog-qualified name — `system.ai.claude-sonnet-4-5`, or a `<catalog>.<schema>.<service>` Unity Catalog model service — routes to the **Unity AI Gateway**.
* A `databricks-*` name — `databricks-claude-sonnet-4-5` — is a pay-per-token endpoint and routes to **Model Serving**.
* A model name that came from a key alias is sent exactly as configured; when it is bare it routes to **Model Serving**.
* Any other bare name — `gpt-5.5`, `claude-opus-5` — is treated as a short name for a ready-to-use `system.ai` model and routes to the **Unity AI Gateway** with the `system.ai.` prefix added (see below).

Set `api_format` explicitly to pin one surface. For production, an explicit setting is safer than relying on the naming convention. Provisioned-throughput endpoints with a custom name need `api_format: "model_serving"` or a key alias, since nothing in their name separates them from a short gateway name.

Model aliases need no extra configuration: alias resolution rewrites the model to its upstream `model_id` before the provider sees it, so the surface is chosen from the upstream name.

## Short names on the Unity AI Gateway

The AI Gateway addresses models by their full Unity Catalog name, but you do not have to spell out the `system.ai` catalog yourself. When a request targets the AI Gateway and the model name is not already catalog-qualified, Bifrost prefixes it with `system.ai.` before sending it upstream:

| You send | Databricks receives |
| - | - |
| `databricks/gpt-5.5` (under `auto` or `ai_gateway`) | `system.ai.gpt-5.5` |
| `databricks/claude-opus-5` (under `auto` or `ai_gateway`) | `system.ai.claude-opus-5` |
| `databricks/system.ai.gpt-5.5` | `system.ai.gpt-5.5` |
| `databricks/main.default.my-service` | `main.default.my-service` |
| `databricks/databricks-claude-sonnet-4-5` under `auto` | `databricks-claude-sonnet-4-5` (Model Serving, no prefix) |

A name counts as catalog-qualified when it has at least two dots, so a version dot such as the one in `gpt-5.5` does not stop the prefix from being added. Names that come from a key alias are always sent exactly as the alias's `model_id`, so an alias is the way to point a short name at a model service in a different catalog.

## Usage

<Tabs>
  <Tab title="Model Serving">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "databricks/databricks-claude-sonnet-4-5",
        "messages": [{"role": "user", "content": "Hello!"}]
      }'
    ```
  </Tab>

  <Tab title="Unity AI Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "databricks/system.ai.claude-sonnet-4-5",
        "messages": [{"role": "user", "content": "Hello!"}]
      }'
    ```
  </Tab>

  <Tab title="Embeddings">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/embeddings \
      -H "Content-Type: application/json" \
      -d '{
        "model": "databricks/databricks-gte-large-en",
        "input": "What is Databricks?"
      }'
    ```
  </Tab>

  <Tab title="Responses API">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/responses \
      -H "Content-Type: application/json" \
      -d '{
        "model": "databricks/databricks-gpt-5",
        "input": "What is a mixture of experts model?"
      }'
    ```

    Bifrost first tries the native `/serving-endpoints/responses` route. Pay-per-token foundation model endpoints commonly decline it (`Responses API passthrough is not supported for model ...`), in which case the request is replayed through Chat Completions and converted back, and later requests for that endpoint skip straight to the emulated path. The Unity AI Gateway is chat-only and is always emulated.
  </Tab>
</Tabs>
