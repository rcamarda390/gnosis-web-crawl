---
title: "Provider Setup: Common Provider Fields (cont. 13)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Common Provider Fields (cont. 13)."
relates_to: ["bifrost-deployment-guides-config-json-providers", "bifrost-deployment-guides-config-json-providers-7"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Common Provider Fields (cont. 13).

## Common Provider Fields (cont. 13)

      <Tab title="SGLang">
        ```json theme={null}
        {
          "providers": {
            "sgl": {
              "keys": [
                {
                  "name": "sgl-main",
                  "value": "",
                  "models": ["*"],
                  "weight": 1.0,
                  "sgl_key_config": {
                    "url": "http://sgl-router:30000"
                  }
                }
              ]
            }
          }
        }
        ```
      </Tab>

      <Tab title="HuggingFace / Replicate">
        These providers use `aliases` to map logical model names to provider-specific IDs:

        ```json theme={null}
        {
          "providers": {
            "huggingface": {
              "keys": [
                {
                  "name": "hf-main",
                  "value": "env.HF_API_KEY",
                  "models": ["llama-3", "mixtral"],
                  "weight": 1.0,
                  "aliases": {
                    "llama-3": "meta-llama/Meta-Llama-3-8B-Instruct",
                    "mixtral": "mistralai/Mixtral-8x7B-Instruct-v0.1"
                  }
                }
              ]
            },
            "replicate": {
              "keys": [
                {
                  "name": "replicate-main",
                  "value": "env.REPLICATE_API_KEY",
                  "models": ["llama-3"],
                  "weight": 1.0,
                  "aliases": {
                    "llama-3": "meta/meta-llama-3-70b-instruct"
                  },
                  "replicate_key_config": {
                    "use_deployments_endpoint": false
                  }
                }
              ]
            }
          }
        }
        ```
      </Tab>
    </Tabs>
  </Tab>
</Tabs>

***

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
| `proxy_config.type` | string | `"none"`, `"http"`, `"socks5"`, `"environment"` |
| `proxy_config.url` | string | Proxy server URL |
| `proxy_config.username` | string | Proxy auth username |
| `proxy_config.password` | string | Proxy auth password (`env.` supported) |
| `proxy_config.ca_cert_pem` | string | PEM CA for TLS-intercepting proxies |

Use `"type": "environment"` to pick up `HTTP_PROXY` / `HTTPS_PROXY` env vars automatically.

***

## Multi-Provider Example

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "providers": {
    "openai": {
      "keys": [
        { "name": "openai-primary", "value": "env.OPENAI_API_KEY", "models": ["*"], "weight": 2.0 }
      ]
    },
    "anthropic": {
      "keys": [
        { "name": "anthropic-primary", "value": "env.ANTHROPIC_API_KEY", "models": ["*"], "weight": 1.0 }
      ]
    },
    "groq": {
      "keys": [
        { "name": "groq-primary", "value": "env.GROQ_API_KEY", "models": ["*"], "weight": 1.0 }
      ]
    }
  }
}
```

With three providers and the weights above, traffic is distributed: 50% OpenAI, 25% Anthropic, 25% Groq. If any provider returns an error, Bifrost automatically retries on the next key or provider.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
