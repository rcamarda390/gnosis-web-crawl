---
title: "Noma Security: Configure Bifrost"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/noma-security.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Noma Security: Configure Bifrost."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security-2.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security-4.md
---

# Noma Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/noma-security.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Noma Security: Configure Bifrost.

## Configure Bifrost

> [tab] Web UI
>
> Noma Security configuration in the Bifrost Guardrails Providers screen
>
> 1. Go to Guardrails > Providers.
> 2. Select Noma Security and click Add Configuration.
> 3. Enter a descriptive Name, the Client ID and Client Secret, and optionally the Application ID.
> 4. Optionally enter the Base URL of your Noma region or broker. It defaults to https://api.noma.security.
> 5. Choose the redaction mode and strategy used when Noma masks content.
> 6. Set the timeout, enable the configuration, click Verify, then save it. Verification runs a dry-run scan, so nothing is stored in Noma.
> 7. Under Guardrails > Rules, attach the saved Noma profile to an input, output, or both-phase rule.

> [tab] API
>
> Create the Noma provider configuration with the management API:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/noma-security \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "noma-production",
>     "enabled": true,
>     "config": {
>       "client_id": "env.NOMA_CLIENT_ID",
>       "client_secret": "env.NOMA_CLIENT_SECRET",
>       "application_id": "bifrost-production",
>       "base_url": "https://api.noma.security",
>       "redaction_strategy": "replace",
>       "redaction_mode": "runtime",
>       "timeout": 30
>     }
>   }'
> ```
>
> Fetch the generated configuration ID:
>
> ```bash theme={null}
> curl -X GET http://localhost:8080/api/guardrails/noma-security
> ```
>
> Attach it to a rule by referencing noma-security:<id> in selectedGuardrailProfiles:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/rules \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "noma-all-traffic",
>     "description": "Apply Noma AI-DR to prompts and completions",
>     "enabled": true,
>     "celExpression": "true",
>     "applyTo": "both",
>     "samplingRate": 100,
>     "timeout": 60,
>     "selectedGuardrailProfiles": ["noma-security:26"]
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
>         "id": 26,
>         "provider_name": "noma-security",
>         "policy_name": "noma-production",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "client_id": "env.NOMA_CLIENT_ID",
>           "client_secret": "env.NOMA_CLIENT_SECRET",
>           "application_id": "bifrost-production",
>           "base_url": "https://api.noma.security",
>           "redaction_strategy": "replace",
>           "redaction_mode": "runtime"
>         }
>       }
>     ],
>     "guardrail_rules": [
>       {
>         "id": 261,
>         "name": "noma-all-traffic",
>         "description": "Apply Noma AI-DR to prompts and completions",
>         "enabled": true,
>         "cel_expression": "true",
>         "apply_to": "both",
>         "sampling_rate": 100,
>         "timeout": 60,
>         "provider_config_ids": [26]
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
>       - id: 26
>         provider_name: "noma-security"
>         policy_name: "noma-production"
>         enabled: true
>         timeout: 30
>         config:
>           client_id: "env.NOMA_CLIENT_ID"
>           client_secret: "env.NOMA_CLIENT_SECRET"
>           application_id: "bifrost-production"
>           base_url: "https://api.noma.security"
>           redaction_strategy: "replace"
>           redaction_mode: "runtime"
>
>     rules:
>       - id: 261
>         name: "noma-all-traffic"
>         description: "Apply Noma AI-DR to prompts and completions"
>         enabled: true
>         cel_expression: "true"
>         apply_to: "both"
>         sampling_rate: 100
>         timeout: 60
>         provider_config_ids: [26]
> ```
