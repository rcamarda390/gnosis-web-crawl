---
title: "Patronus AI: Built-In UI Presets"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/patronus-ai.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Patronus AI: Built-In UI Presets."
relates_to: ["bifrost-integrations-guardrails-patronus-ai", "bifrost-integrations-guardrails-patronus-ai-3"]
---

# Patronus AI

> Source: https://docs.getbifrost.ai/integrations/guardrails/patronus-ai.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Patronus AI: Built-In UI Presets.

## Built-In UI Presets

The Bifrost dashboard exposes common Patronus evaluator presets:

| Preset | Evaluator | Criteria |
| - | - | - |
| Detect PII | `pii` | - |
| Detect Toxicity | `toxicity-perspective-api` | - |
| Prompt Injection | `judge` | `patronus:prompt-injection` |
| Answer Refusal | `judge` | `patronus:answer-refusal` |
| Is Concise | `judge` | `patronus:is-concise` |
| Is Helpful | `judge` | `patronus:is-helpful` |
| Is Polite | `judge` | `patronus:is-polite` |
| No Apologies | `judge` | `patronus:no-apologies` |
| No OpenAI Reference | `judge` | `patronus:no-openai-reference` |
| No Age Bias | `judge` | `patronus:no-age-bias` |
| No Gender Bias | `judge` | `patronus:no-gender-bias` |
| No Racial Bias | `judge` | `patronus:no-racial-bias` |
| Is JSON | `judge` | `patronus:is-json` |
| Is Code | `judge` | `patronus:is-code` |
| Is CSV | `judge` | `patronus:is-csv` |

You can also select **Custom evaluator** and provide your own `evaluator` and optional `criteria`.

## Configuration

<Tabs group="patronus-config">
  <Tab title="Web UI">
    1. Go to **Guardrails** > **Providers**.
    2. Select **Patronus AI**.
    3. Click **Add Configuration**.

    <Frame>
      <img src="https://mintcdn.com/bifrost/Rw9aUmTlXGVfOga4/media/ui-patronus-config.png?fit=max&auto=format&n=Rw9aUmTlXGVfOga4&q=85&s=d7bb6726b3c9258d434d37542d63d4cb" alt="Patronus AI configuration in Bifrost dashboard" width="2998" height="1652" data-path="media/ui-patronus-config.png" />
    </Frame>

    4. Enter a descriptive **Name**.
    5. Set your **API Key** directly or through an environment variable.
    6. Leave **Base URL** empty or use the default `https://api.patronus.ai`, or set a custom Patronus endpoint.
    7. Add one or more evaluators.
    8. Choose a **Capture** mode. Bifrost defaults to **None**.
    9. Set the timeout and save the configuration.
    10. Attach the configuration to a guardrail rule under **Guardrails** > **Configuration**.
  </Tab>

  <Tab title="API">
    Create the Patronus AI provider configuration directly with the management API. The Enterprise backend registers guardrail provider APIs at `/api/guardrails/{provider}`; the provider type is the path segment (`patronus-ai`), and the API assigns the configuration ID after creation.

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/patronus-ai \
      -H "Content-Type: application/json" \
      -d '{
        "name": "patronus-quality-checks",
        "enabled": true,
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
          "capture": "none",
          "timeout": 30
        }
      }'
    ```
