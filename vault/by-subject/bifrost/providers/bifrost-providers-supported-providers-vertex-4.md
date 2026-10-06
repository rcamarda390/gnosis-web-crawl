---
title: "Vertex AI: 3. API Key (Gemini and Fine-Tuned Models Only)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Vertex AI: 3. API Key (Gemini and Fine-Tuned Models Only)."
relates_to: ["bifrost-providers-supported-providers-vertex", "bifrost-providers-supported-providers-vertex-3", "bifrost-providers-supported-providers-vertex-5"]
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Vertex AI: 3. API Key (Gemini and Fine-Tuned Models Only).

## 3. API Key (Gemini and Fine-Tuned Models Only)

Set `value` to your Vertex API key. API key authentication is supported only for Gemini models and fine-tuned Gemini models. For Anthropic models on Vertex, use Service Account or Application Default Credentials.

<Tabs>
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/yMrf9PoN6zx_eXsX/media/ui-vertex-api-key-auth-setup.png?fit=max&auto=format&n=yMrf9PoN6zx_eXsX&q=85&s=b8e06f34f209af1bcf312568827e325b" alt="Google Vertex AI API Key authentication setup in the Bifrost Web UI showing API Key, Project ID, Region, and Project Number fields" width="3492" height="2366" data-path="media/ui-vertex-api-key-auth-setup.png" />
    </Frame>

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"Google Vertex"**
    2. Click **"Add Key"** (or edit an existing key)
    3. Under **Authentication Method**, select **"API Key"**
    4. Set **API Key**: Your Vertex AI API key
    5. Set **Project ID**: Your Google Cloud project ID
    6. Set **Project Number** (Required only for fine-tuned models): Your GCP project number; leave blank for standard models
    7. Set **Region**: e.g., `us-central1`
    8. Configure **Aliases**: Map short names to fine-tuned model IDs (e.g., `my-model` → `123456789`)
    9. Save
  </Tab>

## 3. API Key (Gemini and Fine-Tuned Models Only) (cont. 1)

  <Tab title="API">
    ```bash theme={null}
    # Step 1: Create the provider
    curl -X POST http://localhost:8080/api/providers \
      -H "Content-Type: application/json" \
      -d '{"provider": "vertex"}'

    # Step 2: Create a key (API Key - Gemini + fine-tuned models)
    curl -X POST http://localhost:8080/api/providers/vertex/keys \
      -H "Content-Type: application/json" \
      -d '{
        "name": "vertex-api-key",
        "value": "env.VERTEX_API_KEY",
        "models": ["gemini-pro", "gemini-2.0-flash", "my-fine-tuned-model"],
        "weight": 1.0,
        "aliases": {
          "my-fine-tuned-model": "123456789"
        },
        "vertex_key_config": {
          "project_id": "env.VERTEX_PROJECT_ID",
          "project_number": "env.VERTEX_PROJECT_NUMBER",
          "region": "us-central1"
        }
      }'
    ```

    <Note>
      **On v1.4.x**, two differences apply:

      * Pass `keys` directly in the `POST /api/providers` body - there is no separate `/api/providers/{provider}/keys` endpoint.
      * Replace the top-level `aliases` with `"deployments"` inside `vertex_key_config`:

      ```json theme={null}
      "vertex_key_config": {
        "project_id": "env.VERTEX_PROJECT_ID",
        "region": "us-central1",
        "deployments": {
          "my-fine-tuned-model": "123456789"
        }
      }
      ```
    </Note>
  </Tab>

## 3. API Key (Gemini and Fine-Tuned Models Only) (cont. 2)

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "vertex": {
          "keys": [
            {
              "name": "vertex-api-key",
              "value": "env.VERTEX_API_KEY",
              "models": ["gemini-pro", "gemini-2.0-flash", "my-fine-tuned-model"],
              "weight": 1.0,
              "aliases": {
                "my-fine-tuned-model": "123456789"
              },
              "vertex_key_config": {
                "project_id": "env.VERTEX_PROJECT_ID",
                "project_number": "env.VERTEX_PROJECT_NUMBER",
                "region": "us-central1"
              }
            }
          ]
        }
      }
    }
    ```

    <Note>
      On **v1.4.x**, use `deployments` inside `vertex_key_config` instead of the
      top-level `aliases` field.
    </Note>
  </Tab>
