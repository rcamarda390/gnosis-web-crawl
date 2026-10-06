---
title: "Secrets Detection: Supported Secret Types (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/secrets-detection.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Secrets Detection: Supported Secret Types (cont. 2)."
relates_to: ["bifrost-enterprise-guardrails-secrets-detection", "bifrost-enterprise-guardrails-secrets-detection-3", "bifrost-enterprise-guardrails-secrets-detection-5"]
---

# Secrets Detection

> Source: https://docs.getbifrost.ai/enterprise/guardrails/secrets-detection.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Secrets Detection: Supported Secret Types (cont. 2).

## Supported Secret Types (cont. 2)

</Accordion>

## Configuration

<Tabs group="secrets-detection-config">
  <Tab title="Web UI">
    1. Go to **Guardrails** > **Providers**.
    2. Select **Secrets Detection**.
    3. Click **Add Configuration**.
    4. Set a descriptive **Name**, for example `block-leaked-credentials`.
    5. Optionally add a **False-positive allowlist**.
    6. Enable the configuration and save it.
    7. Attach the configuration to a guardrail rule under **Guardrails** > **Configuration**.

    <Frame>
      <img src="https://mintcdn.com/bifrost/d0__HexvYWMO6iNf/media/secrets-detection.png?fit=max&auto=format&n=d0__HexvYWMO6iNf&q=85&s=f2de821bf7ffd7193e74685f0236d944" alt="Secrets Detection guardrail configuration with a false-positive allowlist" width="3004" height="1832" data-path="media/secrets-detection.png" />
    </Frame>
  </Tab>

  <Tab title="API">
    Create the Secrets Detection provider configuration directly with the management API. The current Enterprise backend registers guardrail provider APIs at `/api/guardrails/{provider}`; the provider type is the path segment (`secrets`), and the API assigns the configuration ID after creation.

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/secrets \
      -H "Content-Type: application/json" \
      -d '{
        "name": "block-leaked-credentials",
        "enabled": true,
        "config": {
          "timeout": 5,
          "ignored_secret_keywords": ["example", "dummy", "sample-token"],
          "action": "redact",
          "redaction_strategy": "replace",
          "redaction_mode": "logs_only"
        }
      }'
    ```

    To attach it through the API, fetch the generated ID with `GET /api/guardrails/secrets`, then reference it in `selectedGuardrailProfiles` on `POST /api/guardrails/rules`.
  </Tab>

## Configuration (cont. 1)

  <Tab title="config.json">
    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 10,
            "provider_name": "secrets",
            "policy_name": "block-leaked-credentials",
            "enabled": true,
            "timeout": 5,
            "config": {
              "ignored_secret_keywords": ["example", "dummy", "sample-token"],
              "action": "redact",
              "redaction_strategy": "replace",
              "redaction_mode": "logs_only"
            }
          }
        ],
        "guardrail_rules": [
          {
            "id": 101,
            "name": "block-secrets-in-prompts",
            "description": "Block prompts that contain leaked credentials",
            "enabled": true,
            "cel_expression": "headers[\"x-bf-env\"] == \"production\"",
            "query": {
              "combinator": "and",
              "rules": [
                {
                  "field": "headers",
                  "operator": "=",
                  "value": "x-bf-env:production",
                  "valueSource": "value"
                }
              ]
            },
            "apply_to": "input",
            "sampling_rate": 100,
            "timeout": 10,
            "provider_config_ids": [10]
          }
        ]
      }
    }
    ```
  </Tab>
