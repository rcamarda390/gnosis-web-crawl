---
title: "Dash Security: Configure Bifrost (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/dash-security.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Dash Security: Configure Bifrost (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-dash-security.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-dash-security-2.md
---

# Dash Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/dash-security.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Dash Security: Configure Bifrost (cont. 1).

## Configure Bifrost (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 27,
>         "provider_name": "dash-security",
>         "policy_name": "dash-production",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "base_url": "env.DASH_BASE_URL",
>           "api_key": "env.DASH_API_KEY"
>         }
>       }
>     ],
>     "guardrail_rules": [
>       {
>         "id": 271,
>         "name": "dash-all-traffic",
>         "description": "Apply Dash Security policies to prompts and responses",
>         "enabled": true,
>         "cel_expression": "true",
>         "apply_to": "both",
>         "sampling_rate": 100,
>         "timeout": 60,
>         "provider_config_ids": [27]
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
>       - id: 27
>         provider_name: "dash-security"
>         policy_name: "dash-production"
>         enabled: true
>         timeout: 30
>         config:
>           base_url: "env.DASH_BASE_URL"
>           api_key: "env.DASH_API_KEY"
>
>     rules:
>       - id: 271
>         name: "dash-all-traffic"
>         description: "Apply Dash Security policies to prompts and responses"
>         enabled: true
>         cel_expression: "true"
>         apply_to: "both"
>         sampling_rate: 100
>         timeout: 60
>         provider_config_ids: [27]
> ```

## Supported Content

* Prompts and responses: Redact data rewrites prompt and response text. Tool-call arguments can be blocked but are not rewritten.
* Tool results: Shell output, MCP tool results, and other tool results that an agent sends back to the model are checked with the next prompt, within the rule's history setting.
* MCP tool calls: To check MCP tool executions before they run, attach the Dash profile to a separate rule with the mcp target (see [MCP Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md)). A Dash decision to redact a tool call blocks it.

For shared rule behavior, CEL scoping, and audit logging, see [Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md). For how provider-managed rewrites combine with other guardrails, see [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).
