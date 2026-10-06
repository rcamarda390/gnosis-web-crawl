---
title: "AWS Bedrock: 2. Inherited AWS Credentials / IAM Role (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: 2. Inherited AWS Credentials / IAM Role (cont. 1)."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-3", "bifrost-providers-supported-providers-bedrock-5"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: 2. Inherited AWS Credentials / IAM Role (cont. 1).

## 2. Inherited AWS Credentials / IAM Role (cont. 1)

  <Tab title="API">
    ```bash theme={null}
    # Step 1: Create the provider
    curl -X POST http://localhost:8080/api/providers \
      -H "Content-Type: application/json" \
      -d '{"provider": "bedrock"}'

    # Step 2a: System identity - leave credentials empty
    curl -X POST http://localhost:8080/api/providers/bedrock/keys \
      -H "Content-Type: application/json" \
      -d '{
        "name": "bedrock-iam",
        "models": ["*"],
        "weight": 1.0,
        "aliases": {
          "claude-3-5-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0"
        },
        "bedrock_key_config": {
          "region": "us-east-1"
        }
      }'

    # Step 2b: AssumeRole - add role_arn on top
    curl -X POST http://localhost:8080/api/providers/bedrock/keys \
      -H "Content-Type: application/json" \
      -d '{
        "name": "bedrock-assume-role",
        "models": ["*"],
        "weight": 1.0,
        "bedrock_key_config": {
          "region": "us-east-1",
          "role_arn": "env.AWS_ROLE_ARN",
          "external_id": "env.AWS_EXTERNAL_ID",
          "session_name": "bifrost-session"
        }
      }'
    ```

    <Note>
      **On v1.4.x**, two differences apply: - Pass `keys` directly in the `POST
              /api/providers` body - there is no separate `/api/providers/{provider}/keys`
      endpoint. - Replace the top-level `aliases` with `"deployments"` inside
      `bedrock_key_config`.
    </Note>
  </Tab>

## 2. Inherited AWS Credentials / IAM Role (cont. 2)

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "bedrock": {
          "keys": [
            {
              "name": "bedrock-iam",
              "models": ["*"],
              "weight": 1.0,
              "aliases": {
                "claude-3-5-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0"
              },
              "bedrock_key_config": {
                "region": "us-east-1",
                "role_arn": "env.AWS_ROLE_ARN",
                "external_id": "env.AWS_EXTERNAL_ID",
                "session_name": "bifrost-session"
              }
            }
          ]
        }
      }
    }
    ```

    <Note>
      Omit `role_arn`, `external_id`, and `session_name` for plain system identity
      with no role assumption.
    </Note>
  </Tab>

## 2. Inherited AWS Credentials / IAM Role (cont. 3)

  <Tab title="Go SDK">
    ```go theme={null}
    func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
        switch provider {
        case schemas.Bedrock:
            return []schemas.Key{
                {
                    Models: []string{"*"},
                    Weight: 1.0,
                    Aliases: schemas.KeyAliases{
                        "claude-3-5-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0",
                    },
                    BedrockKeyConfig: &schemas.BedrockKeyConfig{
                        // Leave AccessKey and SecretKey empty - resolved from IRSA/instance profile/env vars
                        Region:          schemas.NewSecretVar("us-east-1"),
                        RoleARN:         schemas.NewSecretVar("env.AWS_ROLE_ARN"),         // optional
                        ExternalID:      schemas.NewSecretVar("env.AWS_EXTERNAL_ID"),      // optional
                        RoleSessionName: schemas.NewSecretVar("bifrost-session"),          // optional
                    },
                },
            }, nil
        }
        return nil, fmt.Errorf("provider %s not supported", provider)
    }
    ```
  </Tab>
</Tabs>
