---
title: "Provider Setup: Common Provider Fields (cont. 11)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Common Provider Fields (cont. 11)."
relates_to: ["bifrost-deployment-guides-config-json-providers", "bifrost-deployment-guides-config-json-providers-6", "bifrost-deployment-guides-config-json-providers-8"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Common Provider Fields (cont. 11).

## Common Provider Fields (cont. 11)

    ```json theme={null}
    {
      "providers": {
        "groq": {
          "keys": [
            {
              "name": "groq-primary",
              "value": "env.GROQ_API_KEY",
              "models": ["*"],
              "weight": 1.0
            }
          ]
        },
        "gemini": {
          "keys": [
            {
              "name": "gemini-primary",
              "value": "env.GEMINI_API_KEY",
              "models": ["*"],
              "weight": 1.0
            }
          ]
        },
        "mistral": {
          "keys": [
            {
              "name": "mistral-primary",
              "value": "env.MISTRAL_API_KEY",
              "models": ["*"],
              "weight": 1.0
            }
          ]
        },
        "cohere": {
          "keys": [{ "name": "cohere-main", "value": "env.COHERE_API_KEY", "models": ["*"], "weight": 1.0 }]
        },
        "perplexity": {
          "keys": [{ "name": "perplexity-main", "value": "env.PERPLEXITY_API_KEY", "models": ["*"], "weight": 1.0 }]
        },
        "xai": {
          "keys": [{ "name": "xai-main", "value": "env.XAI_API_KEY", "models": ["*"], "weight": 1.0 }]
        },
        "cerebras": {
          "keys": [{ "name": "cerebras-main", "value": "env.CEREBRAS_API_KEY", "models": ["*"], "weight": 1.0 }]
        },
        "deepseek": {
          "keys": [{ "name": "deepseek-main", "value": "env.DEEPSEEK_API_KEY", "models": ["*"], "weight": 1.0 }]
        },
        "openrouter": {
          "keys": [{ "name": "openrouter-main", "value": "env.OPENROUTER_API_KEY", "models": ["*"], "weight": 1.0 }]
        },
        "nebius": {
          "keys": [{ "name": "nebius-main", "value": "env.NEBIUS_API_KEY", "models": ["*"], "weight": 1.0 }]
        }
      }
    }
    ```
  </Tab>

  <Tab title="Self-Hosted">
    ### Self-Hosted Providers

    Self-hosted providers point to a URL you operate. No API key is typically required (`"value": ""`).

## Common Provider Fields (cont. 12)

    <Tabs>
      <Tab title="Ollama">
        ```json theme={null}
        {
          "providers": {
            "ollama": {
              "keys": [
                {
                  "name": "ollama-local",
                  "value": "",
                  "models": ["*"],
                  "weight": 1.0,
                  "ollama_key_config": {
                    "url": "http://localhost:11434"
                  }
                }
              ]
            }
          }
        }
        ```

        Using an env var for the URL (useful across environments):

        ```json theme={null}
        {
          "ollama_key_config": {
            "url": "env.OLLAMA_URL"
          }
        }
        ```
      </Tab>

      <Tab title="vLLM">
        vLLM instances are model-specific - one key per served model:

        ```json theme={null}
        {
          "providers": {
            "vllm": {
              "keys": [
                {
                  "name": "vllm-llama3-70b",
                  "value": "",
                  "models": ["llama-3-70b"],
                  "weight": 1.0,
                  "vllm_key_config": {
                    "url": "http://vllm-server:8000",
                    "model_name": "meta-llama/Meta-Llama-3-70B-Instruct"
                  }
                },
                {
                  "name": "vllm-mistral",
                  "value": "",
                  "models": ["mistral-7b"],
                  "weight": 1.0,
                  "vllm_key_config": {
                    "url": "http://vllm-mistral:8000",
                    "model_name": "mistralai/Mistral-7B-Instruct-v0.3"
                  }
                }
              ]
            }
          }
        }
        ```
      </Tab>
