---
title: "Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 14)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 14)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-8.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-10.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 14).

## OAuth-minted keys (oauth_key_config) (cont. 14)

> [tab] Self-Hosted
>
> ### Self-Hosted Providers
>
> Self-hosted providers point to a URL you operate. No API key is typically required ("value": "").
>
> > [tab] Ollama
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "ollama": {
> >       "keys": [
> >         {
> >           "name": "ollama-local",
> >           "value": "",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "ollama_key_config": {
> >             "url": "http://localhost:11434"
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
> >
> > Using an env var for the URL (useful across environments):
> >
> > ```json theme={null}
> > {
> >   "ollama_key_config": {
> >     "url": "env.OLLAMA_URL"
> >   }
> > }
> > ```
>
> > [tab] vLLM
> >
> > vLLM instances are model-specific - one key per served model:
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "vllm": {
> >       "keys": [
> >         {
> >           "name": "vllm-llama3-70b",
> >           "value": "",
> >           "models": ["llama-3-70b"],
> >           "weight": 1.0,
> >           "vllm_key_config": {
> >             "url": "http://vllm-server:8000",
> >             "model_name": "meta-llama/Meta-Llama-3-70B-Instruct"
> >           }
> >         },
> >         {
> >           "name": "vllm-mistral",
> >           "value": "",
> >           "models": ["mistral-7b"],
> >           "weight": 1.0,
> >           "vllm_key_config": {
> >             "url": "http://vllm-mistral:8000",
> >             "model_name": "mistralai/Mistral-7B-Instruct-v0.3"
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
>
> > [tab] SGLang
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "sgl": {
> >       "keys": [
> >         {
> >           "name": "sgl-main",
> >           "value": "",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "sgl_key_config": {
> >             "url": "http://sgl-router:30000"
> >           }

## OAuth-minted keys (oauth_key_config) (cont. 15)

> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
>
> > [tab] HuggingFace / Replicate
> >
> > These providers use aliases to map logical model names to provider-specific IDs:
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "huggingface": {
> >       "keys": [
> >         {
> >           "name": "hf-main",
> >           "value": "env.HF_API_KEY",
> >           "models": ["llama-3", "mixtral"],
> >           "weight": 1.0,
> >           "aliases": {
> >             "llama-3": "meta-llama/Meta-Llama-3-8B-Instruct",
> >             "mixtral": "mistralai/Mixtral-8x7B-Instruct-v0.1"
> >           }
> >         }
> >       ]
> >     },
> >     "replicate": {
> >       "keys": [
> >         {
> >           "name": "replicate-main",
> >           "value": "env.REPLICATE_API_KEY",
> >           "models": ["llama-3"],
> >           "weight": 1.0,
> >           "aliases": {
> >             "llama-3": "meta/meta-llama-3-70b-instruct"
> >           },
> >           "replicate_key_config": {
> >             "use_deployments_endpoint": false
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```

## Proxy Configuration

Route provider traffic through an HTTP or SOCKS5 proxy:

```json theme={null}
{
  "providers": {
    "openai": {
      "keys": [
        { "name": "primary", "value": "env.OPENAI_API_KEY", "models": ["*"], "weight": 1.0 }
      ],
      "proxy_config": {
        "type": "http",
        "url": "http://proxy.corp.example.com:3128",
        "username": "env.PROXY_USER",
        "password": "env.PROXY_PASS"
      }
    }
  }
}
```

| Field | Type | Options |
| - | - | - |
| proxy_config.type | string | "none", "http", "socks5", "environment" |
| proxy_config.url | string | Proxy server URL |
| proxy_config.username | string | Proxy auth username |
| proxy_config.password | string | Proxy auth password (env. supported) |
| proxy_config.ca_cert_pem | string | PEM CA for TLS-intercepting proxies |

Use "type": "environment" to pick up HTTP_PROXY / HTTPS_PROXY env vars automatically.
