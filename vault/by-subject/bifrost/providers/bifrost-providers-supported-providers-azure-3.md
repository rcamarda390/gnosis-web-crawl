---
title: "Azure: 1. Default Credential (System Identity) (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure: 1. Default Credential (System Identity) (cont. 2)."
relates_to: ["bifrost-providers-supported-providers-azure", "bifrost-providers-supported-providers-azure-2", "bifrost-providers-supported-providers-azure-4"]
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure: 1. Default Credential (System Identity) (cont. 2).

## 1. Default Credential (System Identity) (cont. 2)

  <Tab title="Go SDK">
    ```go theme={null}
    func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
        switch provider {
        case schemas.Azure:
            return []schemas.Key{
                {
                    Value:  schemas.EnvVar{}, // Leave empty - Bifrost uses DefaultAzureCredential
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

## 2. Azure Entra ID (Service Principal)

Set `client_id`, `client_secret`, and `tenant_id` to authenticate with a Service Principal. This takes priority over API key and managed identity.

<Tabs>
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/yMrf9PoN6zx_eXsX/media/ui-azure-entra-id-auth-setup.png?fit=max&auto=format&n=yMrf9PoN6zx_eXsX&q=85&s=216306ecf03901df54c370570f94844a" alt="Azure Entra ID (Service Principal) authentication setup in the Bifrost Web UI showing Client ID, Client Secret, Tenant ID, and Endpoint fields" width="3524" height="2400" data-path="media/ui-azure-entra-id-auth-setup.png" />
    </Frame>

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"Azure"**
    2. Click **"Add Key"** (or edit an existing key)
    3. Under **Authentication Method**, select **"Entra ID (Service Principal)"**
    4. Set **Client ID**: Your Azure Entra ID client ID
    5. Set **Client Secret**: Your Azure Entra ID client secret
    6. Set **Tenant ID**: Your Azure Entra ID tenant ID
    7. Set **Endpoint**: Your Azure OpenAI resource URL
    8. Set **Scopes** (Optional): Override the default OAuth scope (`https://cognitiveservices.azure.com/.default`). Any configured scopes **replace** the default entirely - if you customize this field, you must include all required scopes (the default is not automatically added)
    9. Configure **Aliases**: Map model names to deployment IDs
    10. Save
  </Tab>

## 2. Azure Entra ID (Service Principal) (cont. 1)

  <Tab title="API">
    ```bash theme={null}
    # Step 1: Create the provider
    curl -X POST http://localhost:8080/api/providers \
      -H "Content-Type: application/json" \
      -d '{"provider": "azure"}'

    # Step 2: Create a key (Service Principal)
    curl -X POST http://localhost:8080/api/providers/azure/keys \
      -H "Content-Type: application/json" \
      -d '{
        "name": "azure-entra-key",
        "value": "",
        "models": ["*"],
        "weight": 1.0,
        "aliases": {
          "gpt-4o": "my-gpt4o-deployment",
          "gpt-4o-mini": "my-mini-deployment",
          "claude-3-5-sonnet": "my-claude-deployment"
        },
        "azure_key_config": {
          "endpoint": "env.AZURE_ENDPOINT",
          "client_id": "env.AZURE_CLIENT_ID",
          "client_secret": "env.AZURE_CLIENT_SECRET",
          "tenant_id": "env.AZURE_TENANT_ID",
          "scopes": ["https://cognitiveservices.azure.com/.default"]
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
