---
title: "Overview: Profile Properties"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Profile Properties."
relates_to: ["bifrost-enterprise-guardrails", "bifrost-enterprise-guardrails-8", "bifrost-enterprise-guardrails-10"]
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Profile Properties.

## Profile Properties

| Property | Type | Required | Description |
| - | - | - | - |
| `id` | integer | Yes | Unique identifier for the profile |
| `provider_name` | string | Yes | Provider type: `regex`, `secrets`, `prompt-guardrail`, `presidio`, `azure-pii`, `bedrock`, `azure`, `model-armor`, `crowdstrike-aidr`, `grayswan`, `patronus-ai`, `lakera`, `repelloai-argus`, or `singulr-ai` |
| `policy_name` | string | Yes | Descriptive name for the policy |
| `enabled` | boolean | Yes | Whether the profile is active |
| `config` | object | No | Provider-specific configuration |

## Creating Profiles

<Tabs group="profiles-config">
  <Tab title="Web UI">
    1. **Navigate to Providers**
       * Go to **Guardrails** > **Providers**
       * Click **Add Profile**

    <Frame>
      <img src="https://mintcdn.com/bifrost/ybRKIoKPYjpUizJp/media/guardrails/guardrails-rule-list-2.png?fit=max&auto=format&n=ybRKIoKPYjpUizJp&q=85&s=33e21785e47b9a8c1a1222843cee59f5" alt="Create guardrail profile form" width="3492" height="2100" data-path="media/guardrails/guardrails-rule-list-2.png" />
    </Frame>

    2. **Select Provider Type**
       * Choose a supported Bifrost-managed or external provider

    3. **Configure Provider Settings**
       * Enter credentials and endpoint information for external providers, local settings for native providers, or the judge provider, model, and policy for Prompt Guardrails
       * Configure provider-specific detection, decision, or transformation settings
       * See the provider-specific page for detailed configuration

    4. **Save Profile**
       * Click **Save Profile**
       * The profile is now available for linking to rules
  </Tab>

  <Tab title="API">
    Profiles are managed per provider type at `/api/guardrails/{provider}`, where `{provider}` is one of `secrets`, `regex`, `prompt-guardrail`, `presidio`, `azure-pii`, `bedrock`, `azure`, `model-armor`, `crowdstrike-aidr`, `grayswan`, `patronus-ai`, `lakera`, `repelloai-argus`, or `singulr-ai`. The API assigns the configuration ID after creation.

    **Create a Profile:**

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/bedrock \
      -H "Content-Type: application/json" \
      -d '{
        "name": "PII Detection Profile",
        "enabled": true,
        "config": {
          "access_key": "env.AWS_ACCESS_KEY_ID",
          "secret_key": "env.AWS_SECRET_ACCESS_KEY",
          "guardrail_arn": "arn:aws:bedrock:us-east-1:123456789:guardrail/abc123",
          "guardrail_version": "1",
          "region": "us-east-1"
        }
      }'
    ```

## Creating Profiles (cont. 1)

    **List All Profiles (grouped by provider):**

    ```bash theme={null}
    curl -X GET http://localhost:8080/api/guardrails \
      -H "Content-Type: application/json"

    # Response
    [
      {
        "name": "regex",
        "configs": [
          { "id": 1, "name": "PII Detection", "enabled": true, "patterns": [...] }
        ]
      },
      {
        "name": "bedrock",
        "configs": [
          { "id": 2, "name": "PII Detection Profile", "enabled": true, "guardrail_arn": "...", "region": "us-east-1" }
        ]
      }
    ]
    ```

    To list only a single provider's profiles, hit the provider path directly: `GET /api/guardrails/bedrock`.

    **Update a Profile:**

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/guardrails/bedrock \
      -H "Content-Type: application/json" \
      -d '{
        "id": 1,
        "name": "PII Detection Profile",
        "enabled": false
      }'
    ```

    **Delete a Profile:**

    ```bash theme={null}
    curl -X DELETE http://localhost:8080/api/guardrails/bedrock \
      -H "Content-Type: application/json" \
      -d '{"id": 1}'
    ```
  </Tab>
