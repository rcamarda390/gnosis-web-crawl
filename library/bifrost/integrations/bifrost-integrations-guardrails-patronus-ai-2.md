---
title: "Patronus AI: Built-In UI Presets"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/patronus-ai.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Patronus AI: Built-In UI Presets."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-patronus-ai.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-patronus-ai-3.md
---

# Patronus AI

> Source: https://docs.getbifrost.ai/integrations/guardrails/patronus-ai.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Patronus AI: Built-In UI Presets.

## Built-In UI Presets

The Bifrost dashboard exposes common Patronus evaluator presets:

| Preset | Evaluator | Criteria |
| - | - | - |
| Detect PII | pii | - |
| Detect Toxicity | toxicity-perspective-api | - |
| Prompt Injection | judge | patronus:prompt-injection |
| Answer Refusal | judge | patronus:answer-refusal |
| Is Concise | judge | patronus:is-concise |
| Is Helpful | judge | patronus:is-helpful |
| Is Polite | judge | patronus:is-polite |
| No Apologies | judge | patronus:no-apologies |
| No OpenAI Reference | judge | patronus:no-openai-reference |
| No Age Bias | judge | patronus:no-age-bias |
| No Gender Bias | judge | patronus:no-gender-bias |
| No Racial Bias | judge | patronus:no-racial-bias |
| Is JSON | judge | patronus:is-json |
| Is Code | judge | patronus:is-code |
| Is CSV | judge | patronus:is-csv |

You can also select Custom evaluator and provide your own evaluator and optional criteria.

## Configuration

> [tab] Web UI
>
> 1. Go to Guardrails > Providers.
> 2. Select Patronus AI.
> 3. Click Add Configuration.
>
> Patronus AI configuration in Bifrost dashboard
>
> 4. Enter a descriptive Name.
> 5. Set your API Key directly or through an environment variable.
> 6. Leave Base URL empty or use the default https://api.patronus.ai, or set a custom Patronus endpoint.
> 7. Add one or more evaluators.
> 8. Choose a Capture mode. Bifrost defaults to None.
> 9. Set the timeout and save the configuration.
> 10. Attach the configuration to a guardrail rule under Guardrails > Configuration.

> [tab] API
>
> Create the Patronus AI provider configuration directly with the management API. The Enterprise backend registers guardrail provider APIs at /api/guardrails/{provider}; the provider type is the path segment (patronus-ai), and the API assigns the configuration ID after creation.
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/patronus-ai \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "patronus-quality-checks",
>     "enabled": true,
>     "config": {
>       "api_key": "env.PATRONUS_API_KEY",
>       "base_url": "https://api.patronus.ai",
>       "evaluators": [
>         {
>           "evaluator": "pii",
>           "explain_strategy": "on-fail"
>         },
>         {
>           "evaluator": "judge",
>           "criteria": "patronus:is-concise",
>           "explain_strategy": "on-fail"
>         }
>       ],
>       "capture": "none",
>       "timeout": 30
>     }
>   }'
> ```
>
> To attach it to a rule, fetch the generated config ID with GET /api/guardrails/patronus-ai, then reference it in selectedGuardrailProfiles (in the form patronus-ai:<id>) on POST /api/guardrails/rules.

## Configuration (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 40,
>         "provider_name": "patronus-ai",
>         "policy_name": "patronus-quality-checks",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "api_key": "env.PATRONUS_API_KEY",
>           "base_url": "https://api.patronus.ai",
>           "evaluators": [
>             {
>               "evaluator": "pii",
>               "explain_strategy": "on-fail"
>             },
>             {
>               "evaluator": "judge",
>               "criteria": "patronus:is-concise",
>               "explain_strategy": "on-fail"
>             }
>           ],
>           "capture": "none"
>         }
>       }
>     ],
>     "guardrail_rules": [
>       {
>         "id": 401,
>         "name": "patronus-openai-output",
>         "description": "Run Patronus checks on OpenAI responses",
>         "enabled": true,
>         "cel_expression": "provider == 'openai'",
>         "apply_to": "output",
>         "sampling_rate": 100,
>         "timeout": 30,
>         "provider_config_ids": [40]
>       }
>     ]
>   }
> }
> ```
