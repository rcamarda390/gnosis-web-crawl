---
title: "Singulr AI: Configure Bifrost"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/singulr-ai.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Singulr AI: Configure Bifrost."
relates_to: ["bifrost-integrations-guardrails-singulr-ai", "bifrost-integrations-guardrails-singulr-ai-3"]
---

# Singulr AI

> Source: https://docs.getbifrost.ai/integrations/guardrails/singulr-ai.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Singulr AI: Configure Bifrost.

## Configure Bifrost

<Tabs group="singulr-ai-config">
  <Tab title="Web UI">
    1. Go to **Guardrails** > **Providers**.
    2. Select **Singulr AI** and click **Add Configuration**.
    3. Enter a descriptive **Name**.
    4. Enter the **API Key**, complete **Application ID**, and **Guardrail ID** supplied by Singulr.
    5. Leave **Base URL** blank to use the default Singulr API root, unless Singulr has provided a different endpoint.
    6. Set the timeout, enable the configuration, optionally click **Verify**, then save it.
    7. Under **Guardrails** > **Rules**, attach the saved Singulr profile to an input, output, or both-phase rule.

    <Frame>
      <img src="https://mintcdn.com/bifrost/odDKqO8WeQmLN-LL/media/guardrails/singulr-ai-configuration.png?fit=max&auto=format&n=odDKqO8WeQmLN-LL&q=85&s=0a0f8db7e3a44b26bd269ad5cb811df3" alt="Singulr AI configuration in the Bifrost Guardrails Providers screen" width="3362" height="2034" data-path="media/guardrails/singulr-ai-configuration.png" />
    </Frame>
  </Tab>

  <Tab title="API">
    Create the Singulr AI provider configuration with the management API:

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/singulr-ai \
      -H "Content-Type: application/json" \
      -d '{
        "name": "singulr-ai-production",
        "enabled": true,
        "config": {
          "api_key": "env.SINGULR_API_KEY",
          "application_id": "[APPLICATION_ID]",
          "guardrail_id": "guardrail-1234567890",
          "base_url": "env.SINGULR_BASE_URL",
          "timeout": 30
        }
      }'
    ```

    Fetch the generated configuration ID:

    ```bash theme={null}
    curl -X GET http://localhost:8080/api/guardrails/singulr-ai
    ```

    Attach it to a rule by referencing `singulr-ai:<id>` in `selectedGuardrailProfiles`:

## Configure Bifrost (cont. 1)

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/rules \
      -H "Content-Type: application/json" \
      -d '{
        "name": "singulr-ai-all-traffic",
        "description": "Apply Singulr AI policies to prompts and completions",
        "enabled": true,
        "celExpression": "provider == \"openai\"",
        "applyTo": "both",
        "samplingRate": 100,
        "timeout": 60,
        "selectedGuardrailProfiles": ["singulr-ai:25"]
      }'
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 25,
            "provider_name": "singulr-ai",
            "policy_name": "singulr-ai-production",
            "enabled": true,
            "timeout": 30,
            "config": {
              "api_key": "env.SINGULR_API_KEY",
              "application_id": "[APPLICATION_ID]",
              "guardrail_id": "guardrail-1234567890",
              "base_url": "env.SINGULR_BASE_URL"
            }
          }
        ],
        "guardrail_rules": [
          {
            "id": 251,
            "name": "singulr-ai-all-traffic",
            "description": "Apply Singulr AI policies to prompts and completions",
            "enabled": true,
            "cel_expression": "provider == 'openai'",
            "apply_to": "both",
            "sampling_rate": 100,
            "timeout": 60,
            "provider_config_ids": [25]
          }
        ]
      }
    }
    ```
  </Tab>
