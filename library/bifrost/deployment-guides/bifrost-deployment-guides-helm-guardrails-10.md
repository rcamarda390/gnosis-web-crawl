---
title: "Guardrails: Rules"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Guardrails: Rules."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails-9.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails-11.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails: Rules.

## Rules

Rules are CEL expressions that fire when their condition is met. Set target to "llm" or "mcp" to select the request boundary the rule guards. The target defaults to "llm" when omitted.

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

Rule fields:

## Rules (cont. 1)

| Field | Required | Description |
| - | - | - |
| id | Yes | Unique integer ID |
| name | Yes | Human-readable name |
| description | No | Optional description |
| enabled | Yes | true to activate |
| target | No | "llm" (default) or "mcp" |
| cel_expression | Yes | CEL boolean expression; "true" matches all requests |
| apply_to | Yes | "input", "output", or "both". For MCP rules, input is the tool arguments and output is the tool result |
| sampling_rate | No | 0–100; percentage of requests to check (default: 100) |
| timeout | No | Rule timeout in seconds |
| send_all_conversation_turns | No | true sends all input conversation turns. When false, max_turns_to_send selects the current input plus preceding turns. Omit it to preserve legacy behavior (0 sends all; a positive value limits history). |
| max_turns_to_send | No | Used when send_all_conversation_turns is false: number of preceding conversation turns to include. 0 sends only the current input. |
| evaluation_mode | No | bundled (default) sends all selected turns in one guardrail call; per_turn evaluates each turn in isolation and uses more provider calls |
| stream_replay_event_interval_ms | No | Delay between buffered events after block-capable output guardrails allow a streaming response. Valid range is 0–1000 milliseconds; defaults to 0 (immediate delivery). The dashboard uses 25 when pacing is enabled. |
| output_mode | No | enforce (default) acts on output matches; monitor delivers the response untouched and only logs what the output guardrails would do. Requires apply_to output or both. See [Monitor Mode](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |
| input_timing | No | pre_call (default) finishes the input check before the request is sent; parallel runs it alongside the LLM call and enforces only blocks. parallel requires an LLM rule with apply_to input or both |

## Rules (cont. 2)

| Field | Required | Description |
| - | - | - |
| provider_config_ids | No | Provider ids to invoke when this rule matches, in execution order. See [Profile Execution Order](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |
| profile_execution_mode | No | independent (default) gives every provider the original payload; chained gives each provider the payload as earlier ones redacted or transformed it. See [Chained Profile Execution](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |

send_all_conversation_turns, max_turns_to_send, evaluation_mode, stream_replay_event_interval_ms, and output_mode configure LLM conversation and streaming behavior. They do not change MCP tool execution behavior.
