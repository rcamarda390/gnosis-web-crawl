---
title: "AWS Bedrock: 3. API Key"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: 3. API Key."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-4", "bifrost-providers-supported-providers-bedrock-6"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: 3. API Key.

## 3. API Key

Set `value` to a Bearer token for direct API key authentication. This method uses a Bearer token instead of SigV4 signing and does not support STS AssumeRole.

<Tabs>
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/yMrf9PoN6zx_eXsX/media/ui-bedrock-api-key-auth-setup.png?fit=max&auto=format&n=yMrf9PoN6zx_eXsX&q=85&s=09ce6662648e934d21d62653a3736b47" alt="AWS Bedrock API Key authentication setup in the Bifrost Web UI showing the API Key field and Region" width="3492" height="2366" data-path="media/ui-bedrock-api-key-auth-setup.png" />
    </Frame>

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"AWS Bedrock"**
    2. Click **"Add Key"** (or edit an existing key)
    3. Under **Authentication Method**, select **"API Key"**
    4. Set **API Key**: Your Bedrock API key (Bearer token)
    5. Set **Region**: e.g., `us-east-1`
    6. Configure **Aliases** if needed - see [Inference Profiles & ARN Configuration](#inference-profiles--arn-configuration) when using inference profiles
    7. Save
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    # Step 1: Create the provider
    curl -X POST http://localhost:8080/api/providers \
      -H "Content-Type: application/json" \
      -d '{"provider": "bedrock"}'

    # Step 2: Create a key (API Key / Bearer token)
    curl -X POST http://localhost:8080/api/providers/bedrock/keys \
      -H "Content-Type: application/json" \
      -d '{
        "name": "bedrock-api-key",
        "value": "env.BEDROCK_API_KEY",
        "models": ["*"],
        "weight": 1.0,
        "bedrock_key_config": {
          "region": "us-east-1"
        }
      }'
    ```
  </Tab>

## 3. API Key (cont. 1)

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "bedrock": {
          "keys": [
            {
              "name": "bedrock-api-key",
              "value": "env.BEDROCK_API_KEY",
              "models": ["*"],
              "weight": 1.0,
              "bedrock_key_config": {
                "region": "us-east-1"
              }
            }
          ]
        }
      }
    }
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
        switch provider {
        case schemas.Bedrock:
            return []schemas.Key{
                {
                    Value:  *schemas.NewSecretVar("env.BEDROCK_API_KEY"),
                    Models: []string{"*"},
                    Weight: 1.0,
                    BedrockKeyConfig: &schemas.BedrockKeyConfig{
                        Region: schemas.NewSecretVar("us-east-1"),
                    },
                },
            }, nil
        }
        return nil, fmt.Errorf("provider %s not supported", provider)
    }
    ```
  </Tab>
</Tabs>

**`bedrock_key_config` fields:**

| Field | Required | Default | Description |
| - | - | - | - |
| `region` | Yes | - | AWS region (e.g., `us-east-1`) |
| `access_key` | No | - | AWS access key ID |
| `secret_key` | No | - | AWS secret access key |
| `session_token` | No | - | AWS session token (for temporary credentials) |
| `arn` | No | - | Default inference profile ARN prefix for every model on this key; overridable per deployment (see [Inference Profiles](#inference-profiles--arn-configuration)) |
| `role_arn` | No | - | IAM role ARN for STS AssumeRole |
| `external_id` | No | - | External ID for AssumeRole (when required by trust policy) |
| `session_name` | No | `bifrost-session` | Session name for AssumeRole CloudTrail logs |

**Key-level fields:**

## 3. API Key (cont. 2)

| Field | Required | Description |
| - | - | - |
| `aliases` | No | Map model names to inference profile IDs or Bedrock model IDs (v1.5.0-prerelease2+) |
| `aliases.*.inference_profile_arn` | No | Per-deployment ARN prefix; overrides `bedrock_key_config.arn` (see [Inference Profiles](#inference-profiles--arn-configuration)) |
| `models` | Yes | Models this key can serve; use `["*"]` to allow all |

***
