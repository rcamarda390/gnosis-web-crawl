---
title: "Vertex AI: 1. Service Account JSON (Recommended for Production) (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Vertex AI: 1. Service Account JSON (Recommended for Production) (cont. 1)."
relates_to: ["bifrost-providers-supported-providers-vertex", "bifrost-providers-supported-providers-vertex-3"]
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Vertex AI: 1. Service Account JSON (Recommended for Production) (cont. 1).

## 1. Service Account JSON (Recommended for Production) (cont. 1)

  <Tab title="API">
    ```bash theme={null}
    # Step 1: Create the provider
    curl -X POST http://localhost:8080/api/providers \
      -H "Content-Type: application/json" \
      -d '{"provider": "vertex"}'

    # Step 2: Create a key (Service Account JSON)
    curl -X POST http://localhost:8080/api/providers/vertex/keys \
      -H "Content-Type: application/json" \
      -d '{
        "name": "vertex-sa-key",
        "value": "",
        "models": ["*"],
        "weight": 1.0,
        "vertex_key_config": {
          "project_id": "env.VERTEX_PROJECT_ID",
          "region": "us-central1",
          "auth_credentials": "env.VERTEX_CREDENTIALS"
        }
      }'
    ```

    <Note>
      **On v1.4.x**, two differences apply: - Pass `keys` directly in the `POST
              /api/providers` body - there is no separate `/api/providers/{provider}/keys`
      endpoint. - Use `deployments` inside `vertex_key_config` instead of the
      top-level `aliases` field for fine-tuned model mappings.
    </Note>
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "vertex": {
          "keys": [
            {
              "name": "vertex-sa-key",
              "value": "",
              "models": ["*"],
              "weight": 1.0,
              "vertex_key_config": {
                "project_id": "env.VERTEX_PROJECT_ID",
                "region": "us-central1",
                "auth_credentials": "env.VERTEX_CREDENTIALS"
              }
            }
          ]
        }
      }
    }
    ```

    <Note>
      On **v1.4.x**, use `deployments` inside `vertex_key_config` instead of the
      top-level `aliases` field for fine-tuned model mappings.
    </Note>
  </Tab>

## 1. Service Account JSON (Recommended for Production) (cont. 2)

  <Tab title="Go SDK">
    ```go theme={null}
    func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
        switch provider {
        case schemas.Vertex:
            return []schemas.Key{
                {
                    Value:  schemas.EnvVar{}, // Leave empty when using service account credentials
                    Models: []string{"*"},
                    Weight: 1.0,
                    VertexKeyConfig: &schemas.VertexKeyConfig{
                        ProjectID:       *schemas.NewSecretVar("env.VERTEX_PROJECT_ID"),
                        Region:          *schemas.NewSecretVar("us-central1"),
                        AuthCredentials: *schemas.NewSecretVar("env.VERTEX_CREDENTIALS"), // full service account JSON
                    },
                },
            }, nil
        }
        return nil, fmt.Errorf("provider %s not supported", provider)
    }
    ```
  </Tab>
</Tabs>
