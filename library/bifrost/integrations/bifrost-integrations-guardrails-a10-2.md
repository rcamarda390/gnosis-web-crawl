---
title: "A10 Guardrails: Configure Bifrost"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/a10.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use A10 Guardrails: Configure Bifrost."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-a10.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-a10-3.md
---

# A10 Guardrails

> Source: https://docs.getbifrost.ai/integrations/guardrails/a10.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use A10 Guardrails: Configure Bifrost.

## Configure Bifrost

> [tab] Web UI
>
> 1. Go to Guardrails > Providers.
>
> 2. Select A10 Guardrails and click Add Configuration.
>
> 3. Enter a descriptive Name.
>
> 4. Enter the Firewall base URL and Client ID.
>
> 5. Set the timeout, click Verify, enable the configuration, then save it.
>
> 6. Under Guardrails > Rules, attach the saved A10 profile to an input, output, or both-phase rule.
>
> > [!NOTE]
> >
> > The configuration must be verified before it can be enabled. Changing any field other than Enabled requires verifying again.
>
> A10 Guardrails configuration in the Bifrost Guardrails Providers screen

> [tab] API
>
> Create the A10 provider configuration with the management API:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/a10 \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "a10-production",
>     "enabled": true,
>     "config": {
>       "base_url": "https://firewall.example.com",
>       "client_id": "env.A10_CLIENT_ID",
>       "timeout": 30
>     }
>   }'
> ```
>
> Fetch the generated configuration ID:
>
> ```bash theme={null}
> curl -X GET http://localhost:8080/api/guardrails/a10
> ```
>
> Attach it to a rule by referencing a10:<id> in selectedGuardrailProfiles:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/rules \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "a10-all-traffic",
>     "description": "Apply A10 Guardrails policies to prompts and completions",
>     "enabled": true,
>     "celExpression": "provider == \"openai\"",
>     "applyTo": "both",
>     "samplingRate": 100,
>     "timeout": 60,
>     "selectedGuardrailProfiles": ["a10:26"]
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
>         "provider_name": "a10",
>         "policy_name": "a10-production",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "base_url": "https://firewall.example.com",
>           "client_id": "env.A10_CLIENT_ID"
>         }
>       }
>     ],
>     "guardrail_rules": [
>       {
>         "id": 261,
>         "name": "a10-all-traffic",
>         "description": "Apply A10 Guardrails policies to prompts and completions",
>         "enabled": true,
>         "cel_expression": "provider == 'openai'",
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
>         provider_name: "a10"
>         policy_name: "a10-production"
>         enabled: true
>         timeout: 30
>         config:
>           base_url: "https://firewall.example.com"
>           client_id: "env.A10_CLIENT_ID"
>
>     rules:
>       - id: 261
>         name: "a10-all-traffic"
>         description: "Apply A10 Guardrails policies to prompts and completions"
>         enabled: true
>         cel_expression: "provider == 'openai'"
>         apply_to: "both"
>         sampling_rate: 100
>         timeout: 60
>         provider_config_ids: [26]
> ```
