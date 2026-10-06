---
title: "CrowdStrike AIDR: Configuration"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use CrowdStrike AIDR: Configuration."
relates_to: ["bifrost-integrations-guardrails-crowdstrike-aidr", "bifrost-integrations-guardrails-crowdstrike-aidr-2", "bifrost-integrations-guardrails-crowdstrike-aidr-4"]
---

# CrowdStrike AIDR

> Source: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CrowdStrike AIDR: Configuration.

## Configuration

<Tabs group="crowdstrike-aidr-config">
  <Tab title="Web UI">
    1. Go to **Guardrails** > **Providers**.
    2. Select **CrowdStrike AIDR**.
    3. Click **Add Configuration**.

    <Frame>
      <img src="https://mintcdn.com/bifrost/Rw9aUmTlXGVfOga4/media/ui-crowdstrike-aidr-config.png?fit=max&auto=format&n=Rw9aUmTlXGVfOga4&q=85&s=d63d52a6b5c0d75b72aafb2f770e18e9" alt="CrowdStrike AIDR configuration in Bifrost dashboard" width="2986" height="1560" data-path="media/ui-crowdstrike-aidr-config.png" />
    </Frame>

    4. Enter a descriptive **Name**, such as `crowdstrike-aidr-prod`.
    5. Set **Collector Token** directly or through an environment variable such as `env.CS_AIDR_TOKEN`.
    6. Set **Base URL** to the AIDR base URL from the collector configuration. Leave it empty to use `https://api.crowdstrike.com/aidr/aiguard`.
    7. Optionally set **App ID** and **Collector Instance ID** to improve AIDR log attribution.
    8. Set the timeout and save the configuration.
    9. Go to **Guardrails** > **Configuration** and attach the CrowdStrike AIDR profile to an input, output, or both-phase rule.
  </Tab>

  <Tab title="API">
    Create the CrowdStrike AIDR provider configuration directly with the management API. The provider route is `/api/guardrails/crowdstrike-aidr`.

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/crowdstrike-aidr \
      -H "Content-Type: application/json" \
      -d '{
        "name": "crowdstrike-aidr-prod",
        "enabled": true,
        "config": {
          "api_key": "env.CS_AIDR_TOKEN",
          "base_url": "env.CS_AIDR_BASE_URL",
          "app_id": "bifrost-production",
          "collector_instance_id": "prod-us-east-1",
          "timeout": 30
        }
      }'
    ```

    Fetch the generated configuration ID:

    ```bash theme={null}
    curl -X GET http://localhost:8080/api/guardrails/crowdstrike-aidr \
      -H "Content-Type: application/json"
    ```

## Configuration (cont. 1)

    Attach it to a rule by referencing `crowdstrike-aidr:<id>` in `selectedGuardrailProfiles`:

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/rules \
      -H "Content-Type: application/json" \
      -d '{
        "name": "crowdstrike-aidr-all-chat",
        "description": "Run CrowdStrike AIDR on prompts and completions",
        "enabled": true,
        "celExpression": "true",
        "applyTo": "both",
        "samplingRate": 100,
        "timeout": 60,
        "maxTurnsToSend": 8,
        "selectedGuardrailProfiles": ["crowdstrike-aidr:12"]
      }'
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 70,
            "provider_name": "crowdstrike-aidr",
            "policy_name": "crowdstrike-aidr-prod",
            "enabled": true,
            "timeout": 30,
            "config": {
              "api_key": "env.CS_AIDR_TOKEN",
              "base_url": "env.CS_AIDR_BASE_URL",
              "app_id": "bifrost-production",
              "collector_instance_id": "prod-us-east-1"
            }
          }
        ],
        "guardrail_rules": [
          {
            "id": 701,
            "name": "crowdstrike-aidr-all-chat",
            "description": "Run CrowdStrike AIDR on prompts and completions",
            "enabled": true,
            "cel_expression": "true",
            "apply_to": "both",
            "sampling_rate": 100,
            "timeout": 60,
            "send_all_conversation_turns": false,
            "max_turns_to_send": 8,
            "provider_config_ids": [70]
          }
        ]
      }
    }
    ```
  </Tab>
