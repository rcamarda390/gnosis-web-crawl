---
title: "Provider Setup: Common Provider Fields (cont. 5)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Common Provider Fields (cont. 5)."
relates_to: ["bifrost-deployment-guides-config-json-providers", "bifrost-deployment-guides-config-json-providers-3", "bifrost-deployment-guides-config-json-providers-5"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Common Provider Fields (cont. 5).

## Common Provider Fields (cont. 5)

    <Tabs>
      <Tab title="Static Credentials">
        ```json theme={null}
        {
          "providers": {
            "bedrock": {
              "keys": [
                {
                  "name": "bedrock-static",
                  "value": "",
                  "models": ["*"],
                  "weight": 1.0,
                  "bedrock_key_config": {
                    "region": "us-east-1",
                    "access_key": "env.AWS_ACCESS_KEY_ID",
                    "secret_key": "env.AWS_SECRET_ACCESS_KEY"
                  }
                }
              ]
            }
          }
        }
        ```
      </Tab>

      <Tab title="IAM Role (instance profile / IRSA)">
        When only `region` is set, Bifrost inherits credentials from the AWS SDK default chain - IRSA (IAM Roles for Service Accounts), EC2 instance profile, or `AWS_*` env vars.

        ```json theme={null}
        {
          "providers": {
            "bedrock": {
              "keys": [
                {
                  "name": "bedrock-iam",
                  "value": "",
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

## Common Provider Fields (cont. 6)

      <Tab title="STS AssumeRole">
        ```json theme={null}
        {
          "providers": {
            "bedrock": {
              "keys": [
                {
                  "name": "bedrock-assumerole",
                  "value": "",
                  "models": ["*"],
                  "weight": 1.0,
                  "bedrock_key_config": {
                    "region": "us-west-2",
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
      </Tab>
    </Tabs>

    **Model aliases** (map logical names to Bedrock inference profile IDs):

    ```json theme={null}
    {
      "bedrock_key_config": {
        "region": "us-east-1"
      },
      "aliases": {
        "claude-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0",
        "claude-haiku":  "us.anthropic.claude-3-5-haiku-20241022-v1:0"
      }
    }
    ```

    **Batch API - S3 configuration:**

    ```json theme={null}
    {
      "bedrock_key_config": {
        "region": "us-east-1",
        "access_key": "env.AWS_ACCESS_KEY_ID",
        "secret_key": "env.AWS_SECRET_ACCESS_KEY",
        "batch_s3_config": {
          "buckets": [
            {
              "bucket_name": "my-bedrock-batch-bucket",
              "prefix": "batch/",
              "is_default": true
            }
          ]
        }
      }
    }
    ```
  </Tab>

  <Tab title="AWS Bedrock Mantle">
    ### AWS Bedrock Mantle

    Bedrock Mantle requires `bedrock_mantle_key_config` with a **required** `region` (no default). It authenticates with AWS SigV4 or an optional Bearer API key. See the [Bedrock Mantle provider page](../../providers/supported-providers/bedrock-mantle) for model-ID details.
