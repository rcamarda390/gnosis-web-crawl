---
title: "Azure: 3. Direct Authentication (API Key)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure: 3. Direct Authentication (API Key)."
relates_to: ["bifrost-providers-supported-providers-azure", "bifrost-providers-supported-providers-azure-4", "bifrost-providers-supported-providers-azure-6"]
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure: 3. Direct Authentication (API Key).

## 3. Direct Authentication (API Key)

Provide the Azure API key in the `value` field. Use this for simple setups without managed identity or Service Principal.

<Tabs>
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/yMrf9PoN6zx_eXsX/media/ui-azure-api-key-auth-setup.png?fit=max&auto=format&n=yMrf9PoN6zx_eXsX&q=85&s=138c7bdb51d5e3ba820bf88e1092d332" alt="Azure API Key authentication setup in the Bifrost Web UI showing API Key, Endpoint, and API Version fields" width="3492" height="2366" data-path="media/ui-azure-api-key-auth-setup.png" />
    </Frame>

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"Azure"**
    2. Click **"Add Key"** (or edit an existing key)
    3. Under **Authentication Method**, select **"API Key"**
    4. Set **API Key**: Your Azure API key
    5. Set **Endpoint**: Your Azure OpenAI resource URL
    6. Configure **Aliases**: Map model names to deployment IDs
    7. Save
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    # Step 1: Create the provider
    curl -X POST http://localhost:8080/api/providers \
      -H "Content-Type: application/json" \
      -d '{"provider": "azure"}'

    # Step 2: Create a key (API Key auth)
    curl -X POST http://localhost:8080/api/providers/azure/keys \
      -H "Content-Type: application/json" \
      -d '{
        "name": "azure-api-key",
        "value": "env.AZURE_API_KEY",
        "models": ["*"],
        "weight": 1.0,
        "aliases": {
          "gpt-4o": "my-gpt4o-deployment",
          "gpt-4o-mini": "my-mini-deployment"
        },
        "azure_key_config": {
          "endpoint": "env.AZURE_ENDPOINT"
        }
      }'
    ```

    <Note>
      **On v1.4.x**, two differences apply: - Pass `keys` directly in the `POST
              /api/providers` body - there is no separate `/api/providers/{provider}/keys`
      endpoint. - Move the model mappings from `aliases` into
      `azure_key_config.deployments`.
    </Note>
  </Tab>

## 3. Direct Authentication (API Key) (cont. 1)

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "azure": {
          "keys": [
            {
              "name": "azure-api-key",
              "value": "env.AZURE_API_KEY",
              "models": ["*"],
              "weight": 1.0,
              "aliases": {
                "gpt-4o": "my-gpt4o-deployment",
                "gpt-4o-mini": "my-mini-deployment"
              },
              "azure_key_config": {
                "endpoint": "env.AZURE_ENDPOINT"
              }
            }
          ]
        }
      }
    }
    ```

    <Note>
      On **v1.4.x**, use `deployments` inside `azure_key_config` instead of the
      top-level `aliases` field.
    </Note>
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
        switch provider {
        case schemas.Azure:
            return []schemas.Key{
                {
                    Value:  *schemas.NewSecretVar("env.AZURE_OPENAI_KEY"),
                    Models: []string{"*"},
                    Weight: 1.0,
                    Aliases: schemas.KeyAliases{
                        "gpt-4o":      "my-gpt4o-deployment",
                        "gpt-4o-mini": "my-mini-deployment",
                    },
                    AzureKeyConfig: &schemas.AzureKeyConfig{
                        Endpoint: *schemas.NewSecretVar(os.Getenv("AZURE_ENDPOINT")),
                    },
                },
            }, nil
        }
        return nil, fmt.Errorf("provider %s not supported", provider)
    }
    ```
  </Tab>
</Tabs>

<Note>
  **Authentication precedence:** (1) Entra ID if `client_id`, `client_secret`,
  and `tenant_id` are all set; (2) API key if `value` is non-empty; (3)
  DefaultAzureCredential (managed identity) if neither is provided.
</Note>

**`azure_key_config` fields:**
