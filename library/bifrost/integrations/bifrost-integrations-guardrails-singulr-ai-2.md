---
title: "Singulr AI: Configure Bifrost"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/singulr-ai.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Singulr AI: Configure Bifrost."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-singulr-ai.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-singulr-ai-3.md
---

# Singulr AI

> Source: https://docs.getbifrost.ai/integrations/guardrails/singulr-ai.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Singulr AI: Configure Bifrost.

## Configure Bifrost

> [tab] Web UI
>
> 1. Go to Guardrails > Providers.
> 2. Select Singulr AI and click Add Configuration.
> 3. Enter a descriptive Name.
> 4. Enter the API Key, complete Application ID, and Guardrail ID supplied by Singulr.
> 5. Leave Base URL blank to use the default Singulr API root, unless Singulr has provided a different endpoint.
> 6. Set the timeout, enable the configuration, optionally click Verify, then save it.
> 7. Under Guardrails > Rules, attach the saved Singulr profile to an input, output, or both-phase rule.
>
> Singulr AI configuration in the Bifrost Guardrails Providers screen

> [tab] API
>
> Create the Singulr AI provider configuration with the management API:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/singulr-ai \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "singulr-ai-production",
>     "enabled": true,
>     "config": {
>       "api_key": "env.SINGULR_API_KEY",
>       "application_id": "[APPLICATION_ID]",
>       "guardrail_id": "guardrail-1234567890",
>       "base_url": "env.SINGULR_BASE_URL",
>       "timeout": 30
>     }
>   }'
> ```
>
> Fetch the generated configuration ID:
>
> ```bash theme={null}
> curl -X GET http://localhost:8080/api/guardrails/singulr-ai
> ```
>
> Attach it to a rule by referencing singulr-ai:<id> in selectedGuardrailProfiles:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/rules \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "singulr-ai-all-traffic",
>     "description": "Apply Singulr AI policies to prompts and completions",
>     "enabled": true,
>     "celExpression": "provider == \"openai\"",
>     "applyTo": "both",
>     "samplingRate": 100,
>     "timeout": 60,
>     "selectedGuardrailProfiles": ["singulr-ai:25"]
>   }'
> ```

## Configure Bifrost (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 25,
>         "provider_name": "singulr-ai",
>         "policy_name": "singulr-ai-production",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "api_key": "env.SINGULR_API_KEY",
>           "application_id": "[APPLICATION_ID]",
>           "guardrail_id": "guardrail-1234567890",
>           "base_url": "env.SINGULR_BASE_URL"
>         }
>       }
>     ],
>     "guardrail_rules": [
>       {
>         "id": 251,
>         "name": "singulr-ai-all-traffic",
>         "description": "Apply Singulr AI policies to prompts and completions",
>         "enabled": true,
>         "cel_expression": "provider == 'openai'",
>         "apply_to": "both",
>         "sampling_rate": 100,
>         "timeout": 60,
>         "provider_config_ids": [25]
>       }
>     ]
>   }
> }
> ```

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 25
>         provider_name: "singulr-ai"
>         policy_name: "singulr-ai-production"
>         enabled: true
>         timeout: 30
>         config:
>           api_key: "env.SINGULR_API_KEY"
>           application_id: "[APPLICATION_ID]"
>           guardrail_id: "guardrail-1234567890"
>           base_url: "env.SINGULR_BASE_URL"
>
>     rules:
>       - id: 251
>         name: "singulr-ai-all-traffic"
>         description: "Apply Singulr AI policies to prompts and completions"
>         enabled: true
>         cel_expression: "provider == 'openai'"
>         apply_to: "both"
>         sampling_rate: 100
>         timeout: 60
>         provider_config_ids: [25]
> ```
