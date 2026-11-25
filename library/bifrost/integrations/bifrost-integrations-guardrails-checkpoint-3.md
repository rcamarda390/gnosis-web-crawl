---
title: "Check Point's AI Agent Security: Configure Bifrost (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Check Point's AI Agent Security: Configure Bifrost (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint-2.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint-4.md
---

# Check Point's AI Agent Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Check Point's AI Agent Security: Configure Bifrost (cont. 1).

## Configure Bifrost (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 25,
>         "provider_name": "lakera",
>         "policy_name": "ai-agent-security-production",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "api_key": "env.LAKERA_GUARD_API_KEY",
>           "project_id": "project-1234567890",
>           "base_url": "https://api.lakera.ai",
>           "action": "block"
>         }
>       }
>     ],
>     "guardrail_rules": [
>       {
>         "id": 251,
>         "name": "ai-agent-security-all-model-input",
>         "description": "Screen all prompts with Check Point's AI Agent Security",
>         "enabled": true,
>         "cel_expression": "true",
>         "apply_to": "input",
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
>         provider_name: "lakera"
>         policy_name: "ai-agent-security-production"
>         enabled: true
>         timeout: 30
>         config:
>           api_key: "env.LAKERA_GUARD_API_KEY"
>           project_id: "project-1234567890"
>           base_url: "https://api.lakera.ai"
>           action: "block"
>
>     rules:
>       - id: 251
>         name: "ai-agent-security-all-model-input"
>         description: "Screen all prompts with Check Point's AI Agent Security"
>         enabled: true
>         cel_expression: "true"
>         apply_to: "input"
>         sampling_rate: 100
>         timeout: 60
>         provider_config_ids: [25]
> ```

## Actions And Outcomes

| Bifrost action | Check Point result | Bifrost behavior |
| - | - | - |
| block | flagged: false | Allows the original content unchanged. |
| block | flagged: true | Returns HTTP 400 with GUARDRAIL_INTERVENED. |
| detect_only | Either decision | Allows traffic and records Check Point's decision and detector diagnostics. |
| redact | flagged: true with valid maskable payload spans | Applies the configured Bifrost redaction strategy and mode. |
| redact | flagged: true without safely mappable payload spans | Fails closed with GUARDRAIL_INTERVENED. |
| Any action | Timeout, non-2xx response, missing decision, or malformed response | Treats the provider call as failed. The rule's failure behavior determines whether traffic continues. |

For a blocked request, Bifrost includes the detector summary when Check Point returns one. In LLM Logs, the request is marked Error and shows a message such as Blocked by Check Point's AI Agent Security: Prompt attack detected (confidence: very likely).

```json theme={null}
{
  "type": "guardrail_intervention",
  "status_code": 400,
  "error": {
    "type": "guardrail_intervention",
    "message": "Blocked by Check Point's AI Agent Security: Pii email detected (confidence: confident)"
  }
}
```
