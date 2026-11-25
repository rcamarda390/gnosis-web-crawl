---
title: "Overview: Creating Rules (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Creating Rules (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-6.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-8.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Creating Rules (cont. 1).

## Creating Rules (cont. 1)

> [tab] API
>
> The HTTP API uses camelCase field names (celExpression, applyTo, samplingRate, selectedGuardrailProfiles, profileExecutionMode). The target field remains lowercase and accepts llm or mcp. Profiles are referenced as "<provider-type>:<config-id>" strings (for example, "regex:1", "patronus-ai:6").
>
> Create a Guardrail Rule:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/rules \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "Protect GitHub issue creation",
>     "description": "Inspect arguments before the GitHub tool creates an issue",
>     "enabled": true,
>     "target": "mcp",
>     "celExpression": "mcp_client == \"github\" && mcp_tool == \"create_issue\"",
>     "applyTo": "input",
>     "samplingRate": 100,
>     "timeout": 5000,
>     "selectedGuardrailProfiles": ["regex:1", "bedrock:2"]
>   }'
> ```
>
> List All Rules:
>
> ```bash theme={null}
> curl -X GET http://localhost:8080/api/guardrails/rules \
>   -H "Content-Type: application/json"
>
> # Response
> {
>   "count": 1,
>   "limit": 1,
>   "offset": 0,
>   "rules": [
>     {
>       "id": 1,
>       "name": "Protect GitHub issue creation",
>       "description": "Inspect arguments before the GitHub tool creates an issue",
>       "enabled": true,
>       "target": "mcp",
>       "celExpression": "mcp_client == \"github\" && mcp_tool == \"create_issue\"",
>       "applyTo": "input",
>       "samplingRate": 100,
>       "timeout": 5000,
>       "selectedGuardrailProfiles": ["regex:1", "bedrock:2"]
>     }
>   ]
> }
> ```
>
> Update a Rule:
>
> PUT revalidates against the full rule schema. Send the complete rule body (same shape as POST), not a patch.
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/guardrails/rules/1 \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "Protect GitHub issue creation",
>     "description": "Inspect arguments before the GitHub tool creates an issue",
>     "enabled": false,

## Creating Rules (cont. 2)

>     "target": "mcp",
>     "celExpression": "mcp_client == \"github\" && mcp_tool == \"create_issue\"",
>     "applyTo": "input",
>     "samplingRate": 50,
>     "timeout": 5000,
>     "selectedGuardrailProfiles": ["regex:1", "bedrock:2"]
>   }'
> ```
>
> Delete a Rule:
>
> ```bash theme={null}
> curl -X DELETE http://localhost:8080/api/guardrails/rules/1
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_rules": [
>       {
>         "id": 1,
>         "name": "Block PII in Prompts",
>         "description": "Prevent PII from being sent to LLM providers",
>         "enabled": true,
>         "target": "llm",
>         "cel_expression": "true",
>         "apply_to": "input",
>         "sampling_rate": 100,
>         "timeout": 5000,
>         "provider_config_ids": [1, 2]
>       },
>       {
>         "id": 2,
>         "name": "Content Filter for Responses",
>         "description": "Filter harmful content from LLM responses",
>         "enabled": true,
>         "target": "llm",
>         "cel_expression": "true",
>         "apply_to": "output",
>         "sampling_rate": 100,
>         "timeout": 3000,
>         "send_all_conversation_turns": false,
>         "max_turns_to_send": 8,
>         "evaluation_mode": "per_turn",
>         "provider_config_ids": [2]
>       },
>       {
>         "id": 3,
>         "name": "Protect GitHub issue creation",
>         "description": "Inspect arguments before the GitHub tool creates an issue",
>         "enabled": true,
>         "target": "mcp",
>         "cel_expression": "mcp_client == 'github' && mcp_tool == 'create_issue'",
>         "apply_to": "input",
>         "sampling_rate": 100,
>         "timeout": 2000,
>         "provider_config_ids": [1]
>       }
>     ]
>   }
> }
> ```
