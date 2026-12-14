---
title: "Databricks: Short names on the Unity AI Gateway"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/databricks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Databricks: Short names on the Unity AI Gateway."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks-5.md
---

# Databricks

> Source: https://docs.getbifrost.ai/providers/supported-providers/databricks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Databricks: Short names on the Unity AI Gateway.

## Short names on the Unity AI Gateway

The AI Gateway addresses models by their full Unity Catalog name, but you do not have to spell out the system.ai catalog yourself. When a request targets the AI Gateway and the model name is not already catalog-qualified, Bifrost prefixes it with system.ai. before sending it upstream:

| You send | Databricks receives |
| - | - |
| databricks/gpt-5.5 (under auto or ai_gateway) | system.ai.gpt-5.5 |
| databricks/claude-opus-5 (under auto or ai_gateway) | system.ai.claude-opus-5 |
| databricks/system.ai.gpt-5.5 | system.ai.gpt-5.5 |
| databricks/main.default.my-service | main.default.my-service |
| databricks/databricks-claude-sonnet-4-5 under auto | databricks-claude-sonnet-4-5 (Model Serving, no prefix) |

A name counts as catalog-qualified when it has at least two dots, so a version dot such as the one in gpt-5.5 does not stop the prefix from being added. Names that come from a key alias are always sent exactly as the alias's model_id, so an alias is the way to point a short name at a model service in a different catalog.

## Usage

> [tab] Model Serving
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "databricks/databricks-claude-sonnet-4-5",
>     "messages": [{"role": "user", "content": "Hello!"}]
>   }'
> ```

> [tab] Unity AI Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "databricks/system.ai.claude-sonnet-4-5",
>     "messages": [{"role": "user", "content": "Hello!"}]
>   }'
> ```

> [tab] Embeddings
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/embeddings \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "databricks/databricks-gte-large-en",
>     "input": "What is Databricks?"
>   }'
> ```

> [tab] Responses API
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/responses \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "databricks/databricks-gpt-5",
>     "input": "What is a mixture of experts model?"
>   }'
> ```
>
> Bifrost first tries the native /serving-endpoints/responses route. Pay-per-token foundation model endpoints commonly decline it (Responses API passthrough is not supported for model ...), in which case the request is replayed through Chat Completions and converted back, and later requests for that endpoint skip straight to the emulated path. The Unity AI Gateway is chat-only and is always emulated.

## Reasoning on Claude endpoints

Claude endpoints on Databricks reject reasoning_effort and take Anthropic's thinking object instead. Bifrost translates for you: a reasoning budget (reasoning.max_tokens) is sent as budget_tokens, an effort label is scaled to a budget the same way the Anthropic provider does, and models that only offer adaptive thinking get {"type": "adaptive"}. max_completion_tokens is raised above the budget when you have not set one, because the endpoint requires the ceiling to exceed the budget.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "databricks/databricks-claude-sonnet-4-5",
    "messages": [{"role": "user", "content": "What is 17 * 23?"}],
    "reasoning": {"effort": "high", "max_tokens": 2048}
  }'
```

Every Databricks endpoint, Claude or not, returns reasoning as a content block ({"type": "reasoning", "summary": [...]}). Bifrost lifts it onto reasoning and reasoning_details (with the signature) on the message and on each streaming delta, so clients read it the same way as from any other provider.

To speak the Databricks dialect directly, send thinking as a top-level field; Bifrost passes it through untouched and does not add its own.
