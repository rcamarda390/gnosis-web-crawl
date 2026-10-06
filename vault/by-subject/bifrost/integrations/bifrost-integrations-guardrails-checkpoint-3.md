---
title: "Check Point's AI Agent Security: Configure Bifrost"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Check Point's AI Agent Security: Configure Bifrost."
relates_to: ["bifrost-integrations-guardrails-checkpoint", "bifrost-integrations-guardrails-checkpoint-2", "bifrost-integrations-guardrails-checkpoint-4"]
---

# Check Point's AI Agent Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Check Point's AI Agent Security: Configure Bifrost.

## Configure Bifrost

<Tabs group="lakera-config">
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/ploYPFPLX5gVTMm_/media/guardrails/lakera-bifrost-config.png?fit=max&auto=format&n=ploYPFPLX5gVTMm_&q=85&s=dd6d09b7022a15723df2d3e2166de8af" alt="Check Point's AI Agent Security configuration in Bifrost showing required credentials and redaction controls" width="2710" height="1770" data-path="media/guardrails/lakera-bifrost-config.png" />
    </Frame>

    1. Go to **Guardrails** > **Providers**.
    2. Select **Check Point's AI Agent Security** and click **Add Configuration**.
    3. Enter a descriptive **Name**.
    4. Enter the required **API Key** and **Project ID**.
    5. Choose the Bifrost enforcement **Action**.
    6. For `redact`, choose the **Redaction mode** and **Redaction strategy**.
    7. Leave **Base URL** blank to use `https://api.lakera.ai`, or enter your Check Point regional or enterprise API base.
    8. Set the timeout, enable the configuration, and click **Verify**.
    9. Save the configuration and attach it to a rule under **Guardrails** > **Configuration**.
  </Tab>

  <Tab title="API">
    Create the provider configuration with the Bifrost management API:

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/lakera \
      -H "Content-Type: application/json" \
      -d '{
        "name": "ai-agent-security-production",
        "enabled": true,
        "config": {
          "api_key": "env.LAKERA_GUARD_API_KEY",
          "project_id": "project-1234567890",
          "action": "block",
          "base_url": "https://api.lakera.ai",
          "timeout": 30
        }
      }'
    ```

    Fetch the generated configuration ID:

    ```bash theme={null}
    curl -X GET http://localhost:8080/api/guardrails/lakera \
      -H "Content-Type: application/json"
    ```

    Attach it to a rule by referencing `lakera:<id>` in `selectedGuardrailProfiles`:

## Configure Bifrost (cont. 1)

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/rules \
      -H "Content-Type: application/json" \
      -d '{
        "name": "ai-agent-security-all-model-input",
        "description": "Screen all prompts with Check Point's AI Agent Security",
        "enabled": true,
        "celExpression": "true",
        "applyTo": "input",
        "samplingRate": 100,
        "timeout": 60,
        "selectedGuardrailProfiles": ["lakera:25"]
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
            "provider_name": "lakera",
            "policy_name": "ai-agent-security-production",
            "enabled": true,
            "timeout": 30,
            "config": {
              "api_key": "env.LAKERA_GUARD_API_KEY",
              "project_id": "project-1234567890",
              "base_url": "https://api.lakera.ai",
              "action": "block"
            }
          }
        ],
        "guardrail_rules": [
          {
            "id": 251,
            "name": "ai-agent-security-all-model-input",
            "description": "Screen all prompts with Check Point's AI Agent Security",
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
