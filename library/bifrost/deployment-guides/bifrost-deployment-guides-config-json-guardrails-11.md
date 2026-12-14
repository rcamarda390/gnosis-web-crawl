---
title: "Guardrails: Rules (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Guardrails: Rules (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-10.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-12.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Guardrails: Rules (cont. 1).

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

## Rule Fields

| Field | Required | Description |
| - | - | - |
| id | Yes | Unique integer ID |
| name | Yes | Human-readable name |
| description | No | Optional description |
| enabled | Yes | true to activate |
| target | No | "llm" (default) or "mcp" |
| cel_expression | Yes | CEL boolean expression. "true" matches every request |
| apply_to | Yes | "input", "output", or "both". For MCP rules, input is the tool arguments and output is the tool result |
| sampling_rate | No | 0–100; percentage of requests to evaluate (default: 100) |
| timeout | No | Rule timeout in seconds |
| send_all_conversation_turns | No | true sends all input conversation turns. When false, max_turns_to_send selects the current input plus preceding turns. Omit it to preserve legacy behavior (0 sends all; a positive value limits history). |
| max_turns_to_send | No | Used when send_all_conversation_turns is false: number of preceding conversation turns to include. 0 sends only the current input. |
| exclude_system_prompt | No | true keeps system messages away from the rule's providers, both as content to check and as conversation context; false (default) sends them. LLM rules only. See [Excluding the System Prompt](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |
| evaluation_mode | No | bundled (default) sends all selected turns in one guardrail call; per_turn evaluates each turn in isolation and uses more provider calls |
| stream_replay_event_interval_ms | No | Delay in milliseconds between buffered events after block-capable streaming output guardrails allow the response. 0 sends buffered events immediately; maximum 1000 |
| output_mode | No | enforce (default) acts on output matches; monitor delivers the response untouched and only logs what the output guardrails would do. Requires apply_to output or both. See [Monitor Mode](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |
