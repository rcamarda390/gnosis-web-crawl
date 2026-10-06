---
title: "AWS Bedrock: 1. Explicit Credentials (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: 1. Explicit Credentials (cont. 2)."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-2", "bifrost-providers-supported-providers-bedrock-4"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: 1. Explicit Credentials (cont. 2).

## 1. Explicit Credentials (cont. 2)

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "bedrock": {
          "keys": [
            {
              "name": "bedrock-key",
              "models": ["*"],
              "weight": 1.0,
              "aliases": {
                "claude-3-5-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0"
              },
              "bedrock_key_config": {
                "access_key": "env.AWS_ACCESS_KEY_ID",
                "secret_key": "env.AWS_SECRET_ACCESS_KEY",
                "session_token": "env.AWS_SESSION_TOKEN",
                "region": "us-east-1"
              }
            }
          ]
        }
      }
    }
    ```

    <Note>
      On **v1.4.x**, use `deployments` inside `bedrock_key_config` instead of the
      top-level `aliases` field.
    </Note>
  </Tab>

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
                        AccessKey:    *schemas.NewSecretVar("env.AWS_ACCESS_KEY_ID"),
                        SecretKey:    *schemas.NewSecretVar("env.AWS_SECRET_ACCESS_KEY"),
                        SessionToken: schemas.NewSecretVar("env.AWS_SESSION_TOKEN"),
                        Region:       schemas.NewSecretVar("us-east-1"),
                    },
                },
            }, nil
        }
        return nil, fmt.Errorf("provider %s not supported", provider)
    }
    ```
  </Tab>
</Tabs>

## 2. Inherited AWS Credentials / IAM Role

Uses AWS's default credential chain when static credentials are not configured. That includes IAM roles (IRSA in EKS, ECS task role, EC2 instance profile), environment variables (`AWS_ACCESS_KEY_ID`/`AWS_SECRET_ACCESS_KEY`), and shared credential files.

<Tabs>
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/yMrf9PoN6zx_eXsX/media/ui-bedrock-sts-assume-role-auth-setup.png?fit=max&auto=format&n=yMrf9PoN6zx_eXsX&q=85&s=887d459bbf84b96dc6d89b91a0a06838" alt="AWS Bedrock IAM Role authentication setup in the Bifrost Web UI showing optional Assume Role ARN, External ID, and Session Name fields" width="3492" height="2366" data-path="media/ui-bedrock-sts-assume-role-auth-setup.png" />
    </Frame>

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"AWS Bedrock"**
    2. Click **"Add Key"** (or edit an existing key)
    3. Under **Authentication Method**, select **"IAM Role (Inherited)"**
    4. Set **Region**: e.g., `us-east-1`
    5. Configure **Aliases** if needed - see [Inference Profiles & ARN Configuration](#inference-profiles--arn-configuration) when using inference profiles
    6. *(Optional)* Set **Assume Role ARN**: to assume an IAM role before signing (e.g., `arn:aws:iam::123456789012:role/BedrockRole`)
    7. *(Optional)* Set **External ID**: required when the role's trust policy demands it
    8. *(Optional)* Set **Session Name**: identifies the session in CloudTrail (default: `bifrost-session`)
    9. Save

    For system identity, leave steps 6–8 blank. Ensure your workload has an IAM role with Bedrock permissions attached (via IRSA, ECS task role, or EC2 instance profile), or that `AWS_ACCESS_KEY_ID`/`AWS_SECRET_ACCESS_KEY` are set in the environment.
  </Tab>
