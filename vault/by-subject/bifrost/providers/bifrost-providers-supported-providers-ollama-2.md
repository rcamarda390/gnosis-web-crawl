---
title: "Ollama: Setup & Configuration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/ollama.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Ollama: Setup & Configuration."
relates_to: ["bifrost-providers-supported-providers-ollama", "bifrost-providers-supported-providers-ollama-3"]
---

# Ollama

> Source: https://docs.getbifrost.ai/providers/supported-providers/ollama.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Ollama: Setup & Configuration.

## Setup & Configuration

Configure Ollama as a provider.

<Tabs>
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/provider-dashboard-ollama.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=e34868407135c56fadf75cd97d1600ca" alt="Ollama provider dashboard" width="2048" height="1152" data-path="media/provider-dashboard-ollama.png" />

    1. Navigate to **Models** > **Model Providers**. Look for **Ollama** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **Ollama**.
    2. Click **Add New Server** or edit an existing key.
    3. Set a name for your key.
    4. Leave **API Key** blank for local servers. If your endpoint requires auth, paste a bearer token directly or use an environment variable.
    5. Set **Ollama URL** to `http://localhost:11434` or your remote Ollama endpoint.
    6. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    7. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "ollama": {
          "keys": [
            {
              "name": "ollama-local",
              "value": "",
              "models": [
                "*"
              ],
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
  </Tab>

  <Tab title="API">
    Refer to the API documentation for [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider).
  </Tab>

## Setup & Configuration (cont. 1)

  <Tab title="Go SDK">
    ```go theme={null}
    case schemas.Ollama:
        return []schemas.Key{{
            Name:   "ollama-local",
            Value:  *schemas.NewSecretVar(""),
            Models: []string{"*"},
            Weight: 1.0,
            OllamaKeyConfig: &schemas.OllamaKeyConfig{
                URL: *schemas.NewSecretVar("http://localhost:11434"),
            },
        }}, nil
    ```
  </Tab>
</Tabs>

**Environment Setup:**

1. Install Ollama from [https://ollama.ai](https://ollama.ai)
2. Pull a model:
   ```bash theme={null}
   ollama pull llama3.1
   ollama pull mistral
   ollama pull neural-chat
   ```
3. Start Ollama server:
   ```bash theme={null}
   ollama serve
   ```
4. Verify it is running:
   ```bash theme={null}
   curl http://localhost:11434/api/tags
   ```

***

## Performance Considerations

**Streaming for Large Models:**
For better user experience with large models, use streaming:

```json theme={null}
{
  "model": "llama3.1:latest",
  "messages": [...],
  "stream": true
}
```

**Token Context:**
Different models have different context windows:

* Llama 3.1 70B: 128K tokens
* Mistral 7B: 32K tokens
* Neural Chat 7B: 8K tokens

**GPU Acceleration:**
Ollama automatically uses GPU if available. For CPU-only, ensure timeout is sufficient.

***

## Popular Models

| Model | Size | Context | Speed |
| - | - | - | - |
| llama3.1:latest | Varies | 128K | Fast |
| mistral:latest | 7B | 32K | Very Fast |
| neural-chat:latest | 7B | 8K | Very Fast |
| orca-mini:latest | 3B | 3K | Very Fast |
| openchat:latest | 7B | 8K | Very Fast |

***
