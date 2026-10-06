---
title: "Repello Argus: Configure Bifrost"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/repello-argus.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Repello Argus: Configure Bifrost."
relates_to: ["bifrost-integrations-guardrails-repello-argus", "bifrost-integrations-guardrails-repello-argus-3"]
---

# Repello Argus

> Source: https://docs.getbifrost.ai/integrations/guardrails/repello-argus.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Repello Argus: Configure Bifrost.

## Configure Bifrost

<Tabs group="repello-argus-config">
  <Tab title="Web UI">
    1. Go to **Guardrails** > **Providers**.
    2. Select **Repello Argus** and click **Add new configuration**.
    3. Enter a descriptive **Name**.
    4. Enter the Repello Argus **API Key** and **Asset ID**.
    5. Leave **Base URL** blank to use `https://argusapi.repello.ai/sdk/v1`, unless Repello has provided a private or proxy endpoint.
    6. Set the timeout, enable the configuration, and click **Verify**.
    7. Save the profile and attach it to a rule under **Guardrails** > **Configuration**.
  </Tab>

  <Tab title="API">
    Create the provider configuration with the Bifrost management API:

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/repelloai-argus \
      -H "Content-Type: application/json" \
      -d '{
        "name": "repello-argus-production",
        "enabled": true,
        "config": {
          "api_key": "env.REPELLO_ARGUS_API_KEY",
          "asset_id": "asset-12345678",
          "base_url": "https://argusapi.repello.ai/sdk/v1",
          "timeout": 30
        }
      }'
    ```

    Fetch the generated configuration ID:

    ```bash theme={null}
    curl -X GET http://localhost:8080/api/guardrails/repelloai-argus \
      -H "Content-Type: application/json"
    ```

    Attach it to a rule by referencing `repelloai-argus:<id>` in `selectedGuardrailProfiles`:

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/rules \
      -H "Content-Type: application/json" \
      -d '{
        "name": "repello-argus-all-input",
        "description": "Screen all prompts with Repello Argus",
        "enabled": true,
        "celExpression": "true",
        "applyTo": "input",
        "samplingRate": 100,
        "timeout": 60,
        "selectedGuardrailProfiles": ["repelloai-argus:25"]
      }'
    ```
  </Tab>

## Configure Bifrost (cont. 1)

  <Tab title="config.json">
    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 25,
            "provider_name": "repelloai-argus",
            "policy_name": "repello-argus-production",
            "enabled": true,
            "timeout": 30,
            "config": {
              "api_key": "env.REPELLO_ARGUS_API_KEY",
              "asset_id": "asset-12345678",
              "base_url": "https://argusapi.repello.ai/sdk/v1"
            }
          }
        ],
        "guardrail_rules": [
          {
            "id": 251,
            "name": "repello-argus-all-input",
            "description": "Screen all prompts with Repello Argus",
            "enabled": true,
            "cel_expression": "true",
            "apply_to": "input",
            "sampling_rate": 100,
            "timeout": 60,
            "provider_config_ids": [25]
          }
        ]
      }
    }
    ```
  </Tab>

  <Tab title="Helm">
    ```yaml theme={null}
    bifrost:
      guardrails:
        providers:
          - id: 25
            provider_name: "repelloai-argus"
            policy_name: "repello-argus-production"
            enabled: true
            timeout: 30
            config:
              api_key: "env.REPELLO_ARGUS_API_KEY"
              asset_id: "asset-12345678"
              base_url: "https://argusapi.repello.ai/sdk/v1"

        rules:
          - id: 251
            name: "repello-argus-all-input"
            description: "Screen all prompts with Repello Argus"
            enabled: true
            cel_expression: "true"
            apply_to: "input"
            sampling_rate: 100
            timeout: 60
            provider_config_ids: [25]
    ```
  </Tab>
</Tabs>
