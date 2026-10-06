---
title: "AWS Bedrock: Example: application inference profile alongside a cross-region profile"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: Example: application inference profile alongside a cross-region profile."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-20", "bifrost-providers-supported-providers-bedrock-22"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: Example: application inference profile alongside a cross-region profile.

## Example: application inference profile alongside a cross-region profile

An application inference profile for Claude Opus 4.8 (resource ID `abc12xyz`, `us-east-1`) served as `claude-opus-4-8-alias`, on the same key as a plain cross-region profile.

<Tabs>
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/BVvl3c9DeClSoUDy/media/ui-bedrock-application-inference-profile.png?fit=max&auto=format&n=BVvl3c9DeClSoUDy&q=85&s=c0821f5f4d7a4f67bca93684e4fb61e1" alt="AWS Bedrock Edit key dialog in the Bifrost Web UI with a deployment row expanded, showing Canonical model name, Model family, and the Bedrock overrides Region and Inference profile ARN fields" width="1320" height="1504" data-path="media/ui-bedrock-application-inference-profile.png" />
    </Frame>

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"AWS Bedrock"** and edit your key
    2. Add a deployment row - **Deployment name**: `claude-opus-4-8-alias`, **Model ID**: `abc12xyz`
    3. Expand the row and set:
       * **Canonical model name**: `claude-opus-4-8` - a profile resource ID carries no pricing information, so cost logs stay empty without this
       * **Model family**: `anthropic` - a profile resource ID is not parseable into a family either
       * **Inference profile ARN**: `arn:aws:bedrock:us-east-1:123456789012:application-inference-profile`
       * **Region**: only when this deployment lives in a different region than the key
    4. Save, then call the model as `bedrock/claude-opus-4-8-alias`
  </Tab>

## Example: application inference profile alongside a cross-region profile (cont. 1)

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "bedrock": {
          "keys": [
            {
              "name": "bedrock-mixed",
              "models": ["*"],
              "weight": 1.0,
              "aliases": {
                "claude-opus-4-8-alias": {
                  "model_id": "abc12xyz",
                  "model_name": "claude-opus-4-8",
                  "model_family": "anthropic",
                  "inference_profile_arn": "arn:aws:bedrock:us-east-1:123456789012:application-inference-profile"
                },
                "claude-sonnet-4-5": "us.anthropic.claude-sonnet-4-5-20250929-v1:0"
              },
              "bedrock_key_config": {
                "access_key": "env.AWS_ACCESS_KEY_ID",
                "secret_key": "env.AWS_SECRET_ACCESS_KEY",
                "region": "us-east-1"
              }
            }
          ]
        }
      }
    }
    ```

    When every model on the key is an application inference profile, drop the per-alias override and set the ARN once:

    ```json theme={null}
    {
      "aliases": {
        "claude-opus-4-8": "abc12xyz",
        "claude-sonnet-4-5": "jkl78mno"
      },
      "bedrock_key_config": {
        "access_key": "env.AWS_ACCESS_KEY_ID",
        "secret_key": "env.AWS_SECRET_ACCESS_KEY",
        "region": "us-east-1",
        "arn": "arn:aws:bedrock:us-east-1:123456789012:application-inference-profile"
      }
    }
    ```
  </Tab>
