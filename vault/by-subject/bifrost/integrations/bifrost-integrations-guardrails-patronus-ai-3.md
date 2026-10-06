---
title: "Patronus AI: Configuration (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/patronus-ai.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Patronus AI: Configuration (cont. 1)."
relates_to: ["bifrost-integrations-guardrails-patronus-ai", "bifrost-integrations-guardrails-patronus-ai-2"]
---

# Patronus AI

> Source: https://docs.getbifrost.ai/integrations/guardrails/patronus-ai.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Patronus AI: Configuration (cont. 1).

## Configuration (cont. 1)

    To attach it to a rule, fetch the generated config ID with `GET /api/guardrails/patronus-ai`, then reference it in `selectedGuardrailProfiles` (in the form `patronus-ai:<id>`) on `POST /api/guardrails/rules`.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 40,
            "provider_name": "patronus-ai",
            "policy_name": "patronus-quality-checks",
            "enabled": true,
            "timeout": 30,
            "config": {
              "api_key": "env.PATRONUS_API_KEY",
              "base_url": "https://api.patronus.ai",
              "evaluators": [
                {
                  "evaluator": "pii",
                  "explain_strategy": "on-fail"
                },
                {
                  "evaluator": "judge",
                  "criteria": "patronus:is-concise",
                  "explain_strategy": "on-fail"
                }
              ],
              "capture": "none"
            }
          }
        ],
        "guardrail_rules": [
          {
            "id": 401,
            "name": "patronus-openai-output",
            "description": "Run Patronus checks on OpenAI responses",
            "enabled": true,
            "cel_expression": "provider == 'openai'",
            "apply_to": "output",
            "sampling_rate": 100,
            "timeout": 30,
            "provider_config_ids": [40]
          }
        ]
      }
    }
    ```
  </Tab>

## Configuration (cont. 2)

  <Tab title="Helm">
    ```yaml theme={null}
    bifrost:
      guardrails:
        providers:
          - id: 40
            provider_name: "patronus-ai"
            policy_name: "patronus-quality-checks"
            enabled: true
            timeout: 30
            config:
              api_key: "env.PATRONUS_API_KEY"
              base_url: "https://api.patronus.ai"
              evaluators:
                - evaluator: "pii"
                  explain_strategy: "on-fail"
                - evaluator: "judge"
                  criteria: "patronus:is-concise"
                  explain_strategy: "on-fail"
              capture: "none"

        rules:
          - id: 401
            name: "patronus-openai-output"
            description: "Run Patronus checks on OpenAI responses"
            enabled: true
            cel_expression: "provider == 'openai'"
            apply_to: "output"
            sampling_rate: 100
            timeout: 30
            provider_config_ids: [40]
    ```
  </Tab>
</Tabs>

For provider comparison and information on configuring guardrail rules and profiles, see [Guardrails](/enterprise/guardrails).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
