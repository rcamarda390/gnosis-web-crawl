---
title: "Guardrails: Rule Fields"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Guardrails: Rule Fields."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-10.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-12.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails: Rule Fields.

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
| evaluation_mode | No | bundled (default) sends all selected turns in one guardrail call; per_turn evaluates each turn in isolation and uses more provider calls |
| stream_replay_event_interval_ms | No | Delay in milliseconds between buffered events after block-capable streaming output guardrails allow the response. 0 sends buffered events immediately; maximum 1000 |
| output_mode | No | enforce (default) acts on output matches; monitor delivers the response untouched and only logs what the output guardrails would do. Requires apply_to output or both. See [Monitor Mode](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |
| input_timing | No | pre_call (default) finishes the input check before the request is sent; parallel runs it alongside the LLM call and enforces only blocks. parallel requires an LLM rule with apply_to input or both |

## Rule Fields (cont. 1)

| Field | Required | Description |
| - | - | - |
| provider_config_ids | No | id values of providers to invoke when this rule matches, in execution order. See [Profile Execution Order](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |
| profile_execution_mode | No | independent (default) gives every provider the original payload; chained gives each provider the payload as earlier ones redacted or transformed it. See [Chained Profile Execution](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |

send_all_conversation_turns, max_turns_to_send, evaluation_mode, stream_replay_event_interval_ms, and output_mode configure LLM conversation and streaming behavior. They do not change MCP tool execution behavior.
