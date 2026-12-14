---
title: "Fireworks: Anthropic-Compatible Endpoints (optional) (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/fireworks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Fireworks: Anthropic-Compatible Endpoints (optional) (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-fireworks.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-fireworks-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-fireworks-4.md
---

# Fireworks

> Source: https://docs.getbifrost.ai/providers/supported-providers/fireworks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Fireworks: Anthropic-Compatible Endpoints (optional) (cont. 1).

## Anthropic-Compatible Endpoints (optional) (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "fireworks": {
>       "keys": [
>         {
>           "name": "fireworks-key-1",
>           "value": "env.FIREWORKS_API_KEY",
>           "models": [
>             "*"
>           ],
>           "weight": 1.0,
>           "use_anthropic_endpoints": true
>         }
>       ]
>     }
>   }
> }
> ```
>
> To override this per-alias (for example, on a virtual key's model config), set use_anthropic_endpoints alongside the alias's model_id:
>
> ```json theme={null}
> {
>   "model_id": "accounts/fireworks/models/deepseek-v3p2",
>   "use_anthropic_endpoints": false
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | use_anthropic_endpoints | boolean | No | Routes chat completions and responses requests through Anthropic-compatible endpoints. Default: false. |

> [!WARNING]
>
> Anthropic's server and client tools (web_search, web_fetch, code_execution, computer, bash, memory, text_editor, tool_search, mcp_toolset) run on Anthropic-operated infrastructure and do not exist on this endpoint. Bifrost drops them from the request rather than letting Fireworks reject the whole call. Your own function tools are never affected.
>
> This matters most for clients that enable a built-in web search by default. Codex is one: forwarding its web_search tool made Fireworks answer tools: server-side web search ("web_search_20250305") is not supported on this endpoint.

## 1. Chat Completions

Fireworks chat completions use the standard OpenAI-compatible wire format.

## Fireworks-specific handling

* prediction is preserved and forwarded.
* Bifrost maps prompt_cache_key to Fireworks prompt_cache_isolation_key for chat-completion cache isolation.
* Assistant reasoning_content is preserved for Fireworks chat-completion models that support reasoning history.

## Filtered Parameters

For Fireworks chat completions, Bifrost removes or rewrites a small set of OpenAI-specific fields before sending the request upstream:

* prompt_cache_key is mapped to Fireworks prompt_cache_isolation_key
* prompt_cache_retention is removed
* verbosity is removed
* store is removed
* web_search_options is removed

## Example

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "fireworks/accounts/fireworks/models/deepseek-v3p2",
    "messages": [
      {"role": "user", "content": "Reply with exactly: fireworks ok"}
    ]
  }'
```

## 2. Responses API

Fireworks Responses use the native Fireworks endpoint:

```text theme={null}
/v1/responses
```

This preserves Responses-only fields and semantics, including:

* previous_response_id
* max_tool_calls
* store
* native responses streaming

With use_anthropic_endpoints enabled on the key or alias, Responses are converted to the Anthropic Messages format and sent to /v1/messages instead. See Anthropic-Compatible Endpoints.

## Example

```bash theme={null}
curl -X POST http://localhost:8080/v1/responses \
  -H "Content-Type: application/json" \
  -d '{
    "model": "fireworks/accounts/fireworks/models/deepseek-v3p2",
    "input": [
      {"role": "user", "content": "Reply with exactly: responses ok"}
    ],
    "max_tool_calls": 2
  }'
```

For continuation requests, Fireworks also supports previous_response_id.

## 3. Text Completions

Fireworks text completions are sent to the native completions endpoint:

```text theme={null}
/v1/completions
```

## Example

```bash theme={null}
curl -X POST http://localhost:8080/v1/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "fireworks/accounts/fireworks/models/deepseek-v3p2",
    "prompt": "In fruits, A is for apple and B is for"
  }'
```

For Fireworks text completions, Bifrost extracts prompt_cache_key from extra_params and maps it to Fireworks prompt_cache_isolation_key.

## 4. Embeddings

Fireworks embeddings are sent to:

```text theme={null}
/v1/embeddings
```

Embedding-capable models may be different from chat/completions models.
