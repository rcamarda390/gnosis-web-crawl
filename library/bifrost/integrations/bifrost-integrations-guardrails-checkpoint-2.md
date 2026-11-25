---
title: "Check Point's AI Agent Security: Configuration Fields"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Check Point's AI Agent Security: Configuration Fields."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint-3.md
---

# Check Point's AI Agent Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Check Point's AI Agent Security: Configuration Fields.

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| api_key | string | Yes | - | Check Point API key. Supports env.LAKERA_GUARD_API_KEY. |
| project_id | string | Yes | - | Check Point project ID. The policy assigned to this project controls screening behavior. |
| base_url | string | No | https://api.lakera.ai | Check Point API base. Use a regional or enterprise base when required. Bifrost accepts the API root, /v2, or the full /v2/guard endpoint and normalizes it. |
| action | enum | No | block | block, detect_only, or redact. |
| redaction_strategy | enum | No | replace | Replacement strategy for non-reversible runtime redaction: replace, mask, or hash. |
| redaction_mode | enum | No | runtime | runtime, logs_only, or runtime_reversible. See [Redaction Modes](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md). |
| timeout | integer | No | 30 | Provider execution timeout in seconds. |

## Configure Bifrost

> [tab] Web UI
>
> Check Point's AI Agent Security configuration in Bifrost showing required credentials and redaction controls
>
> 1. Go to Guardrails > Providers.
> 2. Select Check Point's AI Agent Security and click Add Configuration.
> 3. Enter a descriptive Name.
> 4. Enter the required API Key and Project ID.
> 5. Choose the Bifrost enforcement Action.
> 6. For redact, choose the Redaction mode and Redaction strategy.
> 7. Leave Base URL blank to use https://api.lakera.ai, or enter your Check Point regional or enterprise API base.
> 8. Set the timeout, enable the configuration, and click Verify.
> 9. Save the configuration and attach it to a rule under Guardrails > Configuration.

> [tab] API
>
> Create the provider configuration with the Bifrost management API:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/lakera \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "ai-agent-security-production",
>     "enabled": true,
>     "config": {
>       "api_key": "env.LAKERA_GUARD_API_KEY",
>       "project_id": "project-1234567890",
>       "action": "block",
>       "base_url": "https://api.lakera.ai",
>       "timeout": 30
>     }
>   }'
> ```
>
> Fetch the generated configuration ID:
>
> ```bash theme={null}
> curl -X GET http://localhost:8080/api/guardrails/lakera \
>   -H "Content-Type: application/json"
> ```
>
> Attach it to a rule by referencing lakera:<id> in selectedGuardrailProfiles:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/rules \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "ai-agent-security-all-model-input",
>     "description": "Screen all prompts with Check Point's AI Agent Security",
>     "enabled": true,
>     "celExpression": "true",
>     "applyTo": "input",
>     "samplingRate": 100,
>     "timeout": 60,
>     "selectedGuardrailProfiles": ["lakera:25"]
>   }'
> ```
