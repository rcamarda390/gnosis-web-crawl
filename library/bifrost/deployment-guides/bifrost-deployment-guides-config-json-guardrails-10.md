---
title: "Guardrails: Rules"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Guardrails: Rules."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-9.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-11.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails: Rules.

## Rules

Rules are CEL expressions that fire when their condition matches. Set target to "llm" or "mcp" to select the request boundary the rule guards. The target defaults to "llm" when omitted.

For block-capable streaming output rules, stream_replay_event_interval_ms sets the delay between consecutive buffered events after the response is allowed. It defaults to 0, which sends all buffered events immediately; the dashboard initializes it to 25 when pacing is enabled. When multiple matched block-capable rules specify different positive values, Bifrost uses the largest interval.

All targets expose these request identity variables:

| Variable | Type | Description |
| - | - | - |
| headers | map<string,string> | HTTP request headers |
| virtual_key | string | Virtual key ID |
| customer | string | Customer ID |
| team | string | Team ID |
| user | string | User ID |

LLM rules additionally expose:

| Variable | Type | Description |
| - | - | - |
| model | string | Model name from the request |
| provider | string | Provider name (e.g. "openai") |
| params | map<string,string> | Query parameters |

MCP rules additionally expose:

| Variable | Type | Description |
| - | - | - |
| mcp_client | string | Name of the MCP client executing the tool |
| mcp_tool | string | Name of the MCP tool being executed |
| mcp_arguments | map<string,dyn> | Parsed tool arguments, with values preserving their JSON types |

Target-specific variables are isolated. For example, model is unavailable to MCP rules, and mcp_tool is unavailable to LLM rules.

## Rules (cont. 1)

```json theme={null}
{
  "guardrails_config": {
    "guardrail_rules": [
      {
        "id": 101,
        "name": "block-secrets-input",
        "description": "Block prompts containing credentials",
        "enabled": true,
        "target": "llm",
        "cel_expression": "true",
        "apply_to": "input",
        "sampling_rate": 100,
        "timeout": 10,
        "provider_config_ids": [1]
      },
      {
        "id": 102,
        "name": "content-safety-gpt4o-output",
        "enabled": true,
        "target": "llm",
        "cel_expression": "model == 'gpt-4o'",
        "apply_to": "output",
        "sampling_rate": 100,
        "timeout": 15,
        "send_all_conversation_turns": false,
        "max_turns_to_send": 8,
        "evaluation_mode": "per_turn",
        "stream_replay_event_interval_ms": 25,
        "provider_config_ids": [3]
      },
      {
        "id": 103,
        "name": "grayswan-openai-partial",
        "enabled": true,
        "target": "llm",
        "cel_expression": "provider == 'openai'",
        "apply_to": "input",
        "sampling_rate": 50,
        "timeout": 20,
        "provider_config_ids": [5]
      },
      {
        "id": 104,
        "name": "protect-github-issue-creation",
        "enabled": true,
        "target": "mcp",
        "cel_expression": "mcp_client == 'github' && mcp_tool == 'create_issue'",
        "apply_to": "input",
        "sampling_rate": 100,
        "timeout": 10,
        "provider_config_ids": [1]
      }
    ]
  }
}
```
