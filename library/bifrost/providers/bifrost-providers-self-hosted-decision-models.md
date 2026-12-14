---
title: "Self-Hosted Decision Models"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/self-hosted-decision-models.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Self-Hosted Decision Models."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models-2.md
---

# Self-Hosted Decision Models

> Source: https://docs.getbifrost.ai/providers/self-hosted-decision-models.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Self-Hosted Decision Models.

> Run Laya and Nimble decision models on your own infrastructure and serve them through Bifrost's /v1/decisions as custom TypeSafe providers.

## Overview

[Laya](https://github.com/NandhaKishorM/laya) and [Nimble](https://github.com/bespokelabsai/nimble) are open decision models you run yourself. Both serve TypeSafe's System One API (POST /v1/systemone), so you add each one as a [custom provider](by-subject/bifrost/providers/bifrost-providers-custom-providers.md) on the Typesafe base format. They then work like any other decision model: on [/v1/decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md), on /typesafe/v1/systemone, and as a [router's](by-subject/bifrost/features/bifrost-features-routers.md) classifier.

| | Laya | Nimble |
| - | - | - |
| Runs as | laya-serve, a local Python server | An SGLang server deployed on Modal |
| Models | english, multilingual, typed-decisions | nimble-latest |
| Model listing | No /v1/models: turn List Models off | Has /v1/models: leave it on |
| Auth | Optional bearer token (LAYA_API_KEY) | None on a public deployment |
| Input | Text only | Text only |

> [!TIP]
>
> Running these models in Ollama, vLLM or SGLang? Use the [Ollama](by-subject/bifrost/providers/bifrost-providers-supported-providers-ollama.md), [vLLM](by-subject/bifrost/providers/bifrost-providers-supported-providers-vllm.md) or [SGLang](by-subject/bifrost/providers/bifrost-providers-supported-providers-sgl.md) provider instead; each serves /v1/systemone natively and needs no custom provider. The custom TypeSafe provider below is for servers that are none of these, such as laya-serve or Nimble's own SGLang app.

## 1. Run the server

```bash theme={null}
pip install "laya[serve]"
laya-serve
```

It listens on 0.0.0.0:8000 and loads all three checkpoints at startup. Useful settings:

| Variable | Default | Purpose |
| - | - | - |
| LAYA_PORT | 8000 | Port to listen on |
| LAYA_API_KEY | unset | When set, every request must send Authorization: Bearer <key> |
| LAYA_PRELOAD | 1 | Load checkpoints at startup instead of on first use |
| LAYA_MODELS | all | Comma-separated checkpoints to preload |
| LAYA_MAX_LOADED | 2 | Checkpoints kept in memory, for those loaded on demand |

## 2. Add the provider

> [tab] Web UI
>
> Laya custom provider on the TypeSafe base type, with List Models off and Decisions on
>
> 1. Navigate to Models > Model Providers and click Add New Provider.
> 2. In Add Custom Provider, set Name (for example laya) and Base Format to Typesafe.
> 3. Set Base URL to your server, for example http://localhost:8000.
> 4. Under Allowed Request Types, turn on Decisions and turn List Models off.
> 5. If LAYA_API_KEY is set, add a key with that value. Otherwise, turn on Is Keyless?.
> 6. In the key's Allowed Models, type the checkpoints you use: english, multilingual, typed-decisions.
> 7. Save.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "laya": {
>       "keys": [
>         {
>           "name": "laya-key",
>           "value": "env.LAYA_API_KEY",
>           "models": ["english", "multilingual", "typed-decisions"],
>           "weight": 1
>         }
>       ],
>       "network_config": {
>         "base_url": "http://localhost:8000"
>       },
>       "custom_provider_config": {
>         "base_provider_type": "typesafe",
>         "allowed_requests": {
>           "list_models": false,
>           "decisions": true
>         }
>       }
>     }
>   }
> }
> ```
>
> Without LAYA_API_KEY, drop keys and add "is_key_less": true to custom_provider_config.

> [!WARNING]
>
> Two settings make the provider look broken if missed.
>
> * List Models off. Laya has no /v1/models. With listing on, the provider is marked list_models_failed and the router's classifier settings report it as failing its checks.
> * Allowed Models set. A key that allows every model, on a provider that lists none, makes Bifrost treat Laya as serving *every* model. Requests without a provider prefix, of any type, are then tried on Laya first.
