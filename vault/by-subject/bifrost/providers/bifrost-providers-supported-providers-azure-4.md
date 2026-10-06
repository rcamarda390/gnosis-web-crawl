---
title: "Azure: 2. Azure Entra ID (Service Principal) (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure: 2. Azure Entra ID (Service Principal) (cont. 2)."
relates_to: ["bifrost-providers-supported-providers-azure", "bifrost-providers-supported-providers-azure-3", "bifrost-providers-supported-providers-azure-5"]
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure: 2. Azure Entra ID (Service Principal) (cont. 2).

## 2. Azure Entra ID (Service Principal) (cont. 2)

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "azure": {
          "keys": [
            {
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

## 2. Azure Entra ID (Service Principal) (cont. 3)

  <Tab title="Go SDK">
    ```go theme={null}
    func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
        switch provider {
        case schemas.Azure:
            return []schemas.Key{
                {
                    Value:  schemas.EnvVar{}, // Leave empty for Service Principal auth
                    Models: []string{"*"},
                    Weight: 1.0,
                    Aliases: schemas.KeyAliases{
                        "gpt-4o":            "my-gpt4o-deployment",
                        "gpt-4o-mini":       "my-mini-deployment",
                        "claude-3-5-sonnet": "my-claude-deployment",
                    },
                    AzureKeyConfig: &schemas.AzureKeyConfig{
                        Endpoint:     *schemas.NewSecretVar(os.Getenv("AZURE_ENDPOINT")),
                        ClientID:     schemas.NewSecretVar(os.Getenv("AZURE_CLIENT_ID")),
                        ClientSecret: schemas.NewSecretVar(os.Getenv("AZURE_CLIENT_SECRET")),
                        TenantID:     schemas.NewSecretVar(os.Getenv("AZURE_TENANT_ID")),
                        Scopes:       []string{"https://cognitiveservices.azure.com/.default"},
                    },
                },
            }, nil
        }
        return nil, fmt.Errorf("provider %s not supported", provider)
    }
    ```
  </Tab>
</Tabs>

**Required Azure roles:**

* OpenAI models: `Cognitive Services OpenAI User`
* Anthropic models: `Cognitive Services AI Services User`
