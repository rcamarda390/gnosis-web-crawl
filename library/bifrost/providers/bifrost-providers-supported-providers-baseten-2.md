---
title: "Baseten: Dedicated deployments"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/baseten.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Baseten: Dedicated deployments."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-baseten.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-baseten-3.md
---

# Baseten

> Source: https://docs.getbifrost.ai/providers/supported-providers/baseten.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Baseten: Dedicated deployments.

## Dedicated deployments

Add an alias to the key and set its deployment_url to the deployment's OpenAI-compatible base URL. Find it on the deployment's page in the Baseten dashboard: it ends in /sync/v1. Requests for that alias go to the deployment instead of Model APIs, using the same API key.

The alias model_id is what Bifrost sends as model:

* Engine-Builder (TensorRT-LLM) and BEI deployments ignore model, so any value works. Baseten's examples use not-required.
* vLLM and custom servers need the name the server was started with (--served-model-name). Any other value returns a 404.

Set model_name to the model the deployment runs, so pricing and logs show a real model name instead of not-required.

> [tab] Web UI
>
> 1. Edit the Baseten key and open Deployments.
> 2. Add a deployment. The name is what clients send, for example my-glm, and the model ID is the served model name or not-required.
> 3. Expand the row and fill Deployment URL with the /sync/v1 URL, or an env reference such as env.BASETEN_GLM_DEPLOYMENT_URL.
> 4. Save the key.
>
> The form rejects a literal URL that isn't https.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "baseten": {
>       "keys": [
>         {
>           "name": "baseten-key-1",
>           "value": "env.BASETEN_API_KEY",
>           "models": ["*"],
>           "weight": 1.0,
>           "aliases": {
>             "my-glm": {
>               "model_id": "not-required",
>               "model_name": "zai-org/GLM-5.3",
>               "deployment_url": "https://model-abc123.api.baseten.co/environments/production/sync/v1"
>             },
>             "my-embedder": {
>               "model_id": "not-required",
>               "model_name": "Qwen/Qwen3-Embedding-0.6B",
>               "deployment_url": "env.BASETEN_EMBEDDINGS_DEPLOYMENT_URL"
>             }
>           }
>         }
>       ]
>     }
>   }
> }
> ```

Clients then call the alias like any other model:

## Dedicated deployments (cont. 1)

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "baseten/my-glm",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

A literal deployment_url must be an absolute https URL. Bifrost checks env and vault references when they resolve. If one resolves to an empty value, the request fails rather than falling back to Model APIs. deployment_url is a host Bifrost sends the key to, so it gets the same endpoint-change protection as Azure's per-alias endpoint.

To target a named environment or a specific deployment instead of production, use that deployment's own /sync/v1 URL from the dashboard.

## 1. Chat Completions

## Request parameters

Baseten accepts the usual OpenAI chat parameters, including tools, tool_choice, parallel_tool_calls, response_format (json_object and json_schema), logprobs, top_logprobs, seed, stop, temperature, top_p and the penalties. For the full parameter reference, see [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

Baseten's chat schema rejects fields it doesn't define, so Bifrost adjusts the request before sending it:

| Bifrost parameter | Sent to Baseten |
| - | - |
| max_completion_tokens | max_tokens |
| service_tier, store, prompt_cache_key, verbosity | dropped |
| metadata, safety_identifier, audio, modalities, prediction, web_search_options | dropped |
| Anthropic-only fields (speed, inference_geo, mcp_servers, container, cache_control, task_budget, context_management) | dropped |
| developer role | system role |

n and best_of only accept 1. Larger values come back as Baseten's own 400.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "baseten/zai-org/GLM-5.3",
    "messages": [{"role": "user", "content": "Hello!"}],
    "max_completion_tokens": 512
  }'
```
