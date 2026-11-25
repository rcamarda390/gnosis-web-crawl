---
title: "Google Model Armor: Configuration Fields"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/google-model-armor.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Google Model Armor: Configuration Fields."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-google-model-armor.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-google-model-armor-2.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-google-model-armor-4.md
---

# Google Model Armor

> Source: https://docs.getbifrost.ai/integrations/guardrails/google-model-armor.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Google Model Armor: Configuration Fields.

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| project_id | string | Yes | - | Google Cloud project ID that owns the Model Armor template. Supports env.GCP_PROJECT_ID. |
| location | string | Yes | - | Model Armor template location. Supports env.GCP_LOCATION. |
| template_id | string | Yes | - | Model Armor template ID. Supports env.GMA_TEMPLATE_ID. |
| auth_type | enum | No | default_credential | default_credential or service_account_json. Supports env.*. |
| service_account_json | string | Conditional | - | Full service account key JSON or an env.* reference. Required when auth_type is service_account_json. |
| base_url | string | No | Regional Model Armor endpoint | Optional custom endpoint or proxy. Usually leave blank. Supports env.*. |
| images_enabled | boolean | No | false | Send supported image blocks to Model Armor. Requires the us or eu multi-region. |
| timeout | integer | No | 30 | Provider execution timeout in seconds. |

## Configuration

> [tab] Web UI
>
> 1. Go to Guardrails > Providers.
> 2. Select Google Model Armor.
> 3. Click Add Configuration.
>
> Google Model Armor configuration in Bifrost dashboard
>
> 4. Enter a descriptive Name, such as model-armor-prod.
> 5. Choose an authentication method:
>    * Google ADC to use credentials available to the Bifrost runtime.
>    * Service Account Key JSON to paste a key or reference an environment variable containing the full key JSON.
> 6. Enter Project ID, Location, and Template ID.
> 7. Leave Base URL blank unless you are routing through a proxy or custom endpoint.
> 8. Turn on Screen Images only when the template uses the us or eu multi-region and should screen supported images.
> 9. Set the timeout and save the configuration.
> 10. Go to Guardrails > Configuration and attach the Google Model Armor profile to an input, output, or both-phase rule.

## Configuration (cont. 1)

> [tab] API
>
> Create the Google Model Armor provider configuration directly with the management API. The provider route is /api/guardrails/model-armor.
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/model-armor \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "model-armor-prod",
>     "enabled": true,
>     "config": {
>       "auth_type": "default_credential",
>       "project_id": "env.GCP_PROJECT_ID",
>       "location": "env.GCP_LOCATION",
>       "template_id": "env.GMA_TEMPLATE_ID",
>       "timeout": 30
>     }
>   }'
> ```
>
> For service account key JSON:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/model-armor \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "model-armor-service-account",
>     "enabled": true,
>     "config": {
>       "auth_type": "service_account_json",
>       "project_id": "env.GCP_PROJECT_ID",
>       "location": "env.GCP_LOCATION",
>       "template_id": "env.GMA_TEMPLATE_ID",
>       "service_account_json": "env.GOOGLE_MODEL_ARMOR_SERVICE_ACCOUNT_JSON",
>       "timeout": 30
>     }
>   }'
> ```
>
> Fetch the generated configuration ID:
>
> ```bash theme={null}
> curl -X GET http://localhost:8080/api/guardrails/model-armor \
>   -H "Content-Type: application/json"
> ```
>
> Attach it to a rule by referencing model-armor:<id> in selectedGuardrailProfiles:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/rules \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "model-armor-gpt-input",
>     "description": "Run Google Model Armor on GPT prompts",
>     "enabled": true,
>     "celExpression": "model == \"gpt-5.4\"",
>     "applyTo": "input",
>     "samplingRate": 100,
>     "timeout": 60,
>     "selectedGuardrailProfiles": ["model-armor:12"]
>   }'
> ```
