---
title: "BytePlus: Setup and configuration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/byteplus.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use BytePlus: Setup and configuration."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-byteplus.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-byteplus-3.md
---

# BytePlus

> Source: https://docs.getbifrost.ai/providers/supported-providers/byteplus.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use BytePlus: Setup and configuration.

## Setup and configuration

Bifrost calls https://ark.ap-southeast.bytepluses.com by default and sends the Ark API key as a bearer token. API keys belong to one region, so to use another region set network_config.base_url to that region's host, for example https://ark.eu-west.bytepluses.com. The same provider also works against Volcengine Ark in mainland China with https://ark.cn-beijing.volces.com and a Volcengine key. Bifrost appends the /api/v3/... paths itself, so the base URL is the host only.

Ark only serves models you have activated in the ModelArk console. A request for any other model fails with a 404 whose error code is ModelNotOpen. The model field takes either a model ID such as deepseek-v4-flash-260425 or an endpoint ID such as ep-20260101000000-abcde.

> [tab] Web UI
>
> 1. Navigate to Models > Model Providers. Look for BytePlus under Configured Providers. If it is missing, click Add New Provider and select BytePlus.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your Ark API key directly or use an environment variable (for example, env.BYTEPLUS_API_KEY).
> 5. Under Allowed Models, list the model or endpoint IDs this key should serve. Ark has no model list endpoint, so these are also the models Bifrost lists for the provider.
> 6. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "byteplus": {
>       "keys": [
>         {
>           "name": "byteplus-key-1",
>           "value": "env.BYTEPLUS_API_KEY",
>           "models": [
>             "deepseek-v4-flash-260425",
>             "skylark-embedding-vision-251215",
>             "dola-seedream-5-0-pro-260628",
>             "dreamina-seedance-2-5-260628"
>           ],
>           "weight": 1.0
>         }
>       ]
>     }
>   }
> }
> ```

> [tab] API
>
> Refer to the API documentation for [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider.md).

## Setup and configuration (cont. 1)

> [tab] Go SDK
>
> ```go theme={null}
> case schemas.BytePlus:
> return []schemas.Key{{
>         Name:   "byteplus-key-1",
>         Value:  *schemas.NewSecretVar("env.BYTEPLUS_API_KEY"),
>         Models: []string{"deepseek-v4-flash-260425", "dola-seedream-5-0-pro-260628"},
>         Weight: 1.0,
>     }}, nil
> ```

## 1. Chat Completions

## Request parameters

BytePlus supports the OpenAI chat parameters Ark documents, including max_completion_tokens, temperature, top_p, tools, tool_choice, response_format, stream and stream_options. For the full parameter reference, see [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

Ark hosts ByteDance's Seed models alongside third-party models such as DeepSeek (deepseek-v4-flash-260425), GLM and gpt-oss-120b. The ModelArk console lists what your account can activate. Some chat models, including deepseek-v4-flash, take text only and reject image_url parts with a 400.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "byteplus/deepseek-v4-flash-260425",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

### Reasoning

Reasoning models such as Seed and DeepSeek V4 think unless told not to. Ark returns the thinking as reasoning_content, which Bifrost exposes as the message's reasoning. reasoning_effort maps onto Ark's values like this:

| Bifrost value | Sent to Ark |
| - | - |
| minimal, low, medium, high | unchanged |
| xhigh, max | high, the top of Ark's range |
| none | thinking: {"type": "disabled"} and no reasoning_effort |
| any effort with extra_params.thinking.type: "disabled" | thinking only, because Ark rejects reasoning_effort when thinking is off |

### Extra parameters

Extra parameters pass through, so Ark-only fields such as thinking, service_tier or repetition_penalty reach the API unchanged.

### Errors

Ark returns OpenAI-shaped errors. Bifrost keeps Ark's string error code, for example ModelNotOpen, InvalidEndpointOrModel.NotFound or RateLimitExceeded.EndpointTPMExceeded, in error.code.
