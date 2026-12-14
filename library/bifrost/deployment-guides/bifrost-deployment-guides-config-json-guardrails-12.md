---
title: "Guardrails: Rule Fields (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Guardrails: Rule Fields (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-11.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Guardrails: Rule Fields (cont. 1).

## Rule Fields (cont. 1)

| Field | Required | Description |
| - | - | - |
| input_timing | No | pre_call (default) finishes the input check before the request is sent; parallel runs it alongside the LLM call and enforces only blocks. parallel requires an LLM rule with apply_to input or both |
| fail_closed | No | true blocks traffic when one of the rule's providers errors, times out, or returns an invalid or partial result; false (default) lets it through and logs the failure. See [Provider Failures](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |
| provider_config_ids | No | id values of providers to invoke when this rule matches, in execution order. See [Profile Execution Order](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |
| profile_execution_mode | No | independent (default) gives every provider the original payload; chained gives each provider the payload as earlier ones redacted or transformed it. See [Chained Profile Execution](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |

send_all_conversation_turns, max_turns_to_send, exclude_system_prompt, evaluation_mode, stream_replay_event_interval_ms, and output_mode configure LLM conversation and streaming behavior. They do not change MCP tool execution behavior.

## Full Example

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY",

  "providers": {
    "openai": {
      "keys": [{ "name": "primary", "value": "env.OPENAI_API_KEY", "models": ["*"], "weight": 1.0 }]
    }
  },

  "guardrails_config": {
    "guardrail_providers": [
      {
        "id": 1,
        "provider_name": "regex",
        "policy_name": "block-secrets",
        "enabled": true,
        "timeout": 5,
        "config": {
          "patterns": [
            { "pattern": "sk-[A-Za-z0-9]{20,}", "description": "OpenAI API key" },
            { "pattern": "AKIA[0-9A-Z]{16}", "description": "AWS access key" }
          ]
        }
      },
      {
        "id": 2,
        "provider_name": "azure",
        "policy_name": "content-safety",
        "enabled": true,
        "timeout": 10,
        "config": {
          "endpoint": "env.AZURE_CONTENT_SAFETY_ENDPOINT",
          "api_key": "env.AZURE_CONTENT_SAFETY_KEY",
          "analyze_enabled": true,
          "analyze_severity_threshold": "medium",
          "jailbreak_shield_enabled": true,
          "indirect_attack_shield_enabled": false
        }
      }
    ],
    "guardrail_rules": [
      {
        "id": 101,
        "name": "block-secrets-input",
        "description": "Block prompts leaking credentials",
        "enabled": true,
        "cel_expression": "true",
        "apply_to": "input",
        "sampling_rate": 100,
        "timeout": 10,
        "provider_config_ids": [1]
      },
      {
        "id": 102,
        "name": "content-safety-both",
        "description": "Azure content safety on all traffic",
        "enabled": true,
        "cel_expression": "true",
        "apply_to": "both",
        "sampling_rate": 100,
        "timeout": 15,
        "send_all_conversation_turns": false,
        "max_turns_to_send": 8,
        "evaluation_mode": "per_turn",
        "stream_replay_event_interval_ms": 25,
        "provider_config_ids": [2]
      }
    ]
  }
}
```
