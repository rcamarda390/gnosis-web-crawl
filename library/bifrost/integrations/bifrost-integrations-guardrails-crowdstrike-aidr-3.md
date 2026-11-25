---
title: "CrowdStrike AIDR: Configuration (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use CrowdStrike AIDR: Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-crowdstrike-aidr.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-crowdstrike-aidr-2.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-crowdstrike-aidr-4.md
---

# CrowdStrike AIDR

> Source: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CrowdStrike AIDR: Configuration (cont. 1).

## Configuration (cont. 1)

> [tab] API
>
> Create the CrowdStrike AIDR provider configuration directly with the management API. The provider route is /api/guardrails/crowdstrike-aidr.
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/crowdstrike-aidr \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "crowdstrike-aidr-prod",
>     "enabled": true,
>     "config": {
>       "api_key": "env.CS_AIDR_TOKEN",
>       "base_url": "env.CS_AIDR_BASE_URL",
>       "app_id": "bifrost-production",
>       "collector_instance_id": "prod-us-east-1",
>       "timeout": 30
>     }
>   }'
> ```
>
> Fetch the generated configuration ID:
>
> ```bash theme={null}
> curl -X GET http://localhost:8080/api/guardrails/crowdstrike-aidr \
>   -H "Content-Type: application/json"
> ```
>
> Attach it to a rule by referencing crowdstrike-aidr:<id> in selectedGuardrailProfiles:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/rules \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "crowdstrike-aidr-all-chat",
>     "description": "Run CrowdStrike AIDR on prompts and completions",
>     "enabled": true,
>     "celExpression": "true",
>     "applyTo": "both",
>     "samplingRate": 100,
>     "timeout": 60,
>     "maxTurnsToSend": 8,
>     "selectedGuardrailProfiles": ["crowdstrike-aidr:12"]
>   }'
> ```

## Configuration (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 70,
>         "provider_name": "crowdstrike-aidr",
>         "policy_name": "crowdstrike-aidr-prod",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "api_key": "env.CS_AIDR_TOKEN",
>           "base_url": "env.CS_AIDR_BASE_URL",
>           "app_id": "bifrost-production",
>           "collector_instance_id": "prod-us-east-1"
>         }
>       }
>     ],
>     "guardrail_rules": [
>       {
>         "id": 701,
>         "name": "crowdstrike-aidr-all-chat",
>         "description": "Run CrowdStrike AIDR on prompts and completions",
>         "enabled": true,
>         "cel_expression": "true",
>         "apply_to": "both",
>         "sampling_rate": 100,
>         "timeout": 60,
>         "send_all_conversation_turns": false,
>         "max_turns_to_send": 8,
>         "provider_config_ids": [70]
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
>       - id: 70
>         provider_name: "crowdstrike-aidr"
>         policy_name: "crowdstrike-aidr-prod"
>         enabled: true
>         timeout: 30
>         config:
>           api_key: "env.CS_AIDR_TOKEN"
>           base_url: "env.CS_AIDR_BASE_URL"
>           app_id: "bifrost-production"
>           collector_instance_id: "prod-us-east-1"
>
>     rules:
>       - id: 701
>         name: "crowdstrike-aidr-all-chat"
>         description: "Run CrowdStrike AIDR on prompts and completions"
>         enabled: true
>         cel_expression: "true"
>         apply_to: "both"
>         sampling_rate: 100
>         timeout: 60
>         send_all_conversation_turns: false
>         max_turns_to_send: 8
>         provider_config_ids: [70]
> ```
