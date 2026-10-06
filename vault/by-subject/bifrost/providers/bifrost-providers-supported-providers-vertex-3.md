---
title: "Vertex AI: 2. Application Default Credentials"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Vertex AI: 2. Application Default Credentials."
relates_to: ["bifrost-providers-supported-providers-vertex", "bifrost-providers-supported-providers-vertex-2", "bifrost-providers-supported-providers-vertex-4"]
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Vertex AI: 2. Application Default Credentials.

## 2. Application Default Credentials

Leave `auth_credentials` empty. Bifrost calls `google.FindDefaultCredentials()` - Google's ADC library - which resolves credentials in this order:

1. `GOOGLE_APPLICATION_CREDENTIALS` env var (path to a JSON credential file)
2. Application default credential file (`~/.config/gcloud/application_default_credentials.json`, written by `gcloud auth application-default login`)
3. GCE/GKE/Cloud Run/App Engine metadata server (attached service account or Workload Identity)

<Tabs>
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/yMrf9PoN6zx_eXsX/media/ui-vertex-default-service-account-auth-setup.png?fit=max&auto=format&n=yMrf9PoN6zx_eXsX&q=85&s=fd3dcc2e41084667b7c8d4cc32ee4b74" alt="Google Vertex AI Application Default Credentials setup in the Bifrost Web UI showing Project ID and Region fields with no credential inputs" width="3492" height="2368" data-path="media/ui-vertex-default-service-account-auth-setup.png" />
    </Frame>

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"Google Vertex"**
    2. Click **"Add Key"** (or edit an existing key)
    3. Under **Authentication Method**, select **"Service Account (Attached)"**
    4. Set **Project ID**: Your Google Cloud project ID
    5. Set **Project Number** (Required only for fine-tuned models): Your GCP project number; leave blank for standard models
    6. Set **Region**: e.g., `us-central1`
    7. Configure **Aliases** if needed
    8. Save

    Ensure `GOOGLE_APPLICATION_CREDENTIALS` is set in your environment, or that Workload Identity / gcloud is configured.
  </Tab>

## 2. Application Default Credentials (cont. 1)

  <Tab title="API">
    ```bash theme={null}
    # Step 1: Create the provider
    curl -X POST http://localhost:8080/api/providers \
      -H "Content-Type: application/json" \
      -d '{"provider": "vertex"}'

    # Step 2: Create a key (Application Default Credentials)
    curl -X POST http://localhost:8080/api/providers/vertex/keys \
      -H "Content-Type: application/json" \
      -d '{
        "name": "vertex-adc-key",
        "value": "",
        "models": ["*"],
        "weight": 1.0,
        "vertex_key_config": {
          "project_id": "env.VERTEX_PROJECT_ID",
          "region": "us-central1",
          "auth_credentials": ""
        }
      }'
    ```

    <Note>
      **On v1.4.x**, pass `keys` directly in the `POST /api/providers` body - there
      is no separate `/api/providers/{provider}/keys` endpoint.
    </Note>
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "vertex": {
          "keys": [
            {
              "name": "vertex-adc-key",
              "value": "",
              "models": ["*"],
              "weight": 1.0,
              "vertex_key_config": {
                "project_id": "env.VERTEX_PROJECT_ID",
                "region": "us-central1",
                "auth_credentials": ""
              }
            }
          ]
        }
      }
    }
    ```
  </Tab>

## 2. Application Default Credentials (cont. 2)

  <Tab title="Go SDK">
    ```go theme={null}
    func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
        switch provider {
        case schemas.Vertex:
            return []schemas.Key{
                {
                    Value:  schemas.EnvVar{},
                    Models: []string{"*"},
                    Weight: 1.0,
                    VertexKeyConfig: &schemas.VertexKeyConfig{
                        ProjectID: *schemas.NewSecretVar("env.VERTEX_PROJECT_ID"),
                        Region:    *schemas.NewSecretVar("us-central1"),
                        // Leave AuthCredentials empty - uses Application Default Credentials
                    },
                },
            }, nil
        }
        return nil, fmt.Errorf("provider %s not supported", provider)
    }
    ```
  </Tab>
</Tabs>
