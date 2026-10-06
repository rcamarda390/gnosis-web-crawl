---
title: "Provider Setup: Common Provider Fields (cont. 7)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Common Provider Fields (cont. 7)."
relates_to: ["bifrost-deployment-guides-config-json-providers", "bifrost-deployment-guides-config-json-providers-4", "bifrost-deployment-guides-config-json-providers-6"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Common Provider Fields (cont. 7).

## Common Provider Fields (cont. 7)

    <Tabs>
      <Tab title="Static Credentials">
        ```json theme={null}
        {
          "providers": {
            "bedrock_mantle": {
              "keys": [
                {
                  "name": "mantle-static",
                  "value": "",
                  "models": ["*"],
                  "weight": 1.0,
                  "bedrock_mantle_key_config": {
                    "region": "us-east-1",
                    "access_key": "env.AWS_ACCESS_KEY_ID",
                    "secret_key": "env.AWS_SECRET_ACCESS_KEY",
                    "session_token": "env.AWS_SESSION_TOKEN"
                  }
                }
              ]
            }
          }
        }
        ```
      </Tab>

      <Tab title="IAM Role (instance profile / IRSA)">
        When only `region` is set, Bifrost inherits credentials from the AWS SDK default chain - IRSA, EC2 instance profile, or `AWS_*` env vars.

        ```json theme={null}
        {
          "providers": {
            "bedrock_mantle": {
              "keys": [
                {
                  "name": "mantle-iam",
                  "value": "",
                  "models": ["*"],
                  "weight": 1.0,
                  "bedrock_mantle_key_config": {
                    "region": "us-east-1"
                  }
                }
              ]
            }
          }
        }
        ```

        To assume an IAM role before requests (works with both inherited and explicit credentials), add `role_arn` (and optionally `external_id` / `session_name`):

        ```json theme={null}
        {
          "bedrock_mantle_key_config": {
            "region": "us-west-2",
            "role_arn": "env.AWS_ROLE_ARN",
            "external_id": "env.AWS_EXTERNAL_ID",
            "session_name": "bifrost-session"
          }
        }
        ```
      </Tab>

## Common Provider Fields (cont. 8)

      <Tab title="API Key (Bearer)">
        Set the top-level `value` to a Bedrock Mantle API key and leave the SigV4 credentials empty (`region` is still required).

        ```json theme={null}
        {
          "providers": {
            "bedrock_mantle": {
              "keys": [
                {
                  "name": "mantle-api-key",
                  "value": "env.BEDROCK_MANTLE_API_KEY",
                  "models": ["*"],
                  "weight": 1.0,
                  "bedrock_mantle_key_config": {
                    "region": "us-east-1"
                  }
                }
              ]
            }
          }
        }
        ```
      </Tab>
    </Tabs>
  </Tab>

  <Tab title="Google Vertex AI">
    ### Google Vertex AI

    Vertex requires `vertex_key_config` with `project_id` and `region`. Two auth modes:

    <Tabs>
      <Tab title="Service Account Key">
        ```json theme={null}
        {
          "providers": {
            "vertex": {
              "keys": [
                {
                  "name": "vertex-sa",
                  "value": "",
                  "models": ["*"],
                  "weight": 1.0,
                  "vertex_key_config": {
                    "project_id": "env.VERTEX_PROJECT_ID",
                    "region": "us-central1",
                    "auth_credentials": "env.VERTEX_AUTH_CREDENTIALS"
                  }
                }
              ]
            }
          }
        }
        ```

        `VERTEX_AUTH_CREDENTIALS` should contain the base64-encoded service account JSON.
      </Tab>

      <Tab title="GKE Workload Identity / ADC">
        When `auth_credentials` is omitted, Bifrost calls `google.FindDefaultCredentials` - which resolves to GKE Workload Identity, GCE metadata server, or `gcloud auth application-default login`.
