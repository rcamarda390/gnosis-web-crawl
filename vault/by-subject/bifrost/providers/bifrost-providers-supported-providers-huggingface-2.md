---
title: "Hugging Face: Setup & Configuration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Hugging Face: Setup & Configuration."
relates_to: ["bifrost-providers-supported-providers-huggingface", "bifrost-providers-supported-providers-huggingface-3"]
---

# Hugging Face

> Source: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Hugging Face: Setup & Configuration.

## Setup & Configuration

Configure Hugging Face as a provider.

<Tabs>
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/provider-dashboard-huggingface.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=2904d6f87cfd94a649c8f1bf92c8db8e" alt="Hugging Face provider dashboard" width="2048" height="1152" data-path="media/provider-dashboard-huggingface.png" />

    1. Navigate to **Models** > **Model Providers**. Look for **Hugging Face** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **Hugging Face**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Paste your API key directly or use an environment variable (for example, `env.HUGGINGFACE_API_KEY`).
    5. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    6. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "huggingface": {
          "keys": [
            {
              "name": "huggingface-key-1",
              "value": "env.HUGGINGFACE_API_KEY",
              "models": [
                "*"
              ],
              "weight": 1.0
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

  <Tab title="Go SDK">
    ```go theme={null}
    case schemas.HuggingFace:
        return []schemas.Key{{
            Name:   "huggingface-key-1",
            Value:  *schemas.NewSecretVar("env.HUGGINGFACE_API_KEY"),
            Models: []string{"*"},
            Weight: 1.0,
        }}, nil
    ```
  </Tab>
</Tabs>

Requests use the model format `huggingface/<inference_provider>/<model_id>` so Bifrost can route each call to the correct Hugging Face inference backend.

## Model Aliases & Identification

Unlike standard providers where model IDs are direct strings (e.g., `gpt-4`), Hugging Face models in Bifrost are identified by a composite key to route requests to the correct inference backend.

**Format**: `huggingface/[inference_provider]/[model_id]`

* **inference\_provider**: The backend service (e.g., `hf-inference`, `fal-ai`, `cerebras`).
* **model\_id**: The actual model identifier on Hugging Face Hub (e.g., `meta-llama/Meta-Llama-3-8B-Instruct`).

**Example**: `huggingface/hf-inference/meta-llama/Meta-Llama-3-8B-Instruct`

This parsing logic is handled in `utils.go` and `models.go`, allowing Bifrost to dynamically route requests based on the model string.

## Request Handling Differences

The Hugging Face provider handles various tasks (Chat, Speech, Transcription) which often require different request structures depending on the underlying inference provider.

## Inference Provider Constraints

Different inference providers have specific limitations and requirements:

#### Payload Limit

HuggingFace API enforces a **2 MB request body limit** across all request types (Chat, Embedding, Speech, Transcription). This constraint applies to:

* JSON request payloads
* Raw audio bytes in transcription requests
* Any other request body data

**Impact**: Large audio files, extensive chat histories, or bulk embedding requests may need to be split or compressed before sending.

#### `fal-ai` Audio Format Restrictions

The `fal-ai` provider has strict audio format requirements:

* **Supported Format**: Only **MP3** (`audio/mpeg`) is accepted
* **Rejected Formats**: WAV (`audio/wav`) and other formats are explicitly rejected
* **Encoding**: Audio must be provided as a **base64-encoded Data URI** in the `audio_url` field

**Validation Logic** (from `core/providers/huggingface/transcription.go`):

```go theme={null}
mimeType := getMimeTypeForAudioType(utils.DetectAudioMimeType(request.Input.File))
if mimeType == "audio/wav" {
    return nil, fmt.Errorf("fal-ai provider does not support audio/wav format; please use a different format like mp3 or ogg")
}
encoded = fmt.Sprintf("data:%s;base64,%s", mimeType, encoded)
```
