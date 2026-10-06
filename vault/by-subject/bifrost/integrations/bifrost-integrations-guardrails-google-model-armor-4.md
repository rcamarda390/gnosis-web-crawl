---
title: "Google Model Armor: Configuration (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/google-model-armor.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Google Model Armor: Configuration (cont. 1)."
relates_to: ["bifrost-integrations-guardrails-google-model-armor", "bifrost-integrations-guardrails-google-model-armor-3", "bifrost-integrations-guardrails-google-model-armor-5"]
---

# Google Model Armor

> Source: https://docs.getbifrost.ai/integrations/guardrails/google-model-armor.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Google Model Armor: Configuration (cont. 1).

## Configuration (cont. 1)

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/model-armor \
      -H "Content-Type: application/json" \
      -d '{
        "name": "model-armor-service-account",
        "enabled": true,
        "config": {
          "auth_type": "service_account_json",
          "project_id": "env.GCP_PROJECT_ID",
          "location": "env.GCP_LOCATION",
          "template_id": "env.GMA_TEMPLATE_ID",
          "service_account_json": "env.GOOGLE_MODEL_ARMOR_SERVICE_ACCOUNT_JSON",
          "timeout": 30
        }
      }'
    ```

    Fetch the generated configuration ID:

    ```bash theme={null}
    curl -X GET http://localhost:8080/api/guardrails/model-armor \
      -H "Content-Type: application/json"
    ```

    Attach it to a rule by referencing `model-armor:<id>` in `selectedGuardrailProfiles`:

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/rules \
      -H "Content-Type: application/json" \
      -d '{
        "name": "model-armor-gpt-input",
        "description": "Run Google Model Armor on GPT prompts",
        "enabled": true,
        "celExpression": "model == \"gpt-5.4\"",
        "applyTo": "input",
        "samplingRate": 100,
        "timeout": 60,
        "selectedGuardrailProfiles": ["model-armor:12"]
      }'
    ```
  </Tab>

## Configuration (cont. 2)

  <Tab title="config.json">
    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 80,
            "provider_name": "model-armor",
            "policy_name": "model-armor-prod",
            "enabled": true,
            "timeout": 30,
            "config": {
              "auth_type": "default_credential",
              "project_id": "env.GCP_PROJECT_ID",
              "location": "env.GCP_LOCATION",
              "template_id": "env.GMA_TEMPLATE_ID"
            }
          }
        ],
        "guardrail_rules": [
          {
            "id": 801,
            "name": "model-armor-gpt-input",
            "description": "Run Google Model Armor on GPT prompts",
            "enabled": true,
            "cel_expression": "model == 'gpt-5.4'",
            "apply_to": "input",
            "sampling_rate": 100,
            "timeout": 60,
            "provider_config_ids": [80]
          }
        ]
      }
    }
    ```

    Service account key JSON:

    ```json theme={null}
    {
      "auth_type": "service_account_json",
      "project_id": "env.GCP_PROJECT_ID",
      "location": "env.GCP_LOCATION",
      "template_id": "env.GMA_TEMPLATE_ID",
      "service_account_json": "env.GOOGLE_MODEL_ARMOR_SERVICE_ACCOUNT_JSON"
    }
    ```
  </Tab>

## Configuration (cont. 3)

  <Tab title="Helm">
    ```yaml theme={null}
    bifrost:
      guardrails:
        providers:
          - id: 80
            provider_name: "model-armor"
            policy_name: "model-armor-prod"
            enabled: true
            timeout: 30
            config:
              auth_type: "default_credential"
              project_id: "env.GCP_PROJECT_ID"
              location: "env.GCP_LOCATION"
              template_id: "env.GMA_TEMPLATE_ID"

        rules:
          - id: 801
            name: "model-armor-gpt-input"
            description: "Run Google Model Armor on GPT prompts"
            enabled: true
            cel_expression: "model == 'gpt-5.4'"
            apply_to: "input"
            sampling_rate: 100
            timeout: 60
            provider_config_ids: [80]
    ```

    Service account key JSON:

    ```yaml theme={null}
    config:
      auth_type: "service_account_json"
      project_id: "env.GCP_PROJECT_ID"
      location: "env.GCP_LOCATION"
      template_id: "env.GMA_TEMPLATE_ID"
      service_account_json: "env.GOOGLE_MODEL_ARMOR_SERVICE_ACCOUNT_JSON"
    ```
  </Tab>
</Tabs>
