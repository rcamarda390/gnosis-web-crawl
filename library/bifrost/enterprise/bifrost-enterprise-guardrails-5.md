---
title: "Overview: Monitor Mode"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Monitor Mode."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-4.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-6.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Monitor Mode.

## Monitor Mode

Set a rule's output_mode to monitor to see what its output guardrails would do before you enforce them.

* The response reaches the client untouched, and a stream is never paused, so time to first token is unchanged.
* Once the response completes, Bifrost evaluates it in the background with the rule's profiles and records the result on the request's log. Nothing is blocked, redacted, or transformed for the client.
* Each match becomes a guardrail_debug.detections[] entry with action (block, redact, transform, or detect) and enforced: false. The stored response is redacted as enforcement would have left it, and the plugin logs carry [output-monitor] lines with each provider's verdict.
* The log entry is written once the evaluation finishes, so it can appear a few seconds after the response.

Monitor mode applies to the output phase only: the rule needs target llm and apply_to output or both, and the input phase of a both rule is still enforced. When enforce and monitor rules match the same request, the enforce rules decide what the client receives and the monitor rules add their findings to the log.

> [!NOTE]
>
> Every monitored response is evaluated; there is no limit on how many evaluations run at once. Each one holds a copy of the response and its log entry until it finishes, for at most 90 seconds, so memory grows with monitored traffic multiplied by the guardrail provider's latency. Use the rule's sampling rate to monitor a share of high-volume traffic.

## Guardrail Rules

Guardrail Rules are custom policies that define when and how content validation occurs. Rules use CEL (Common Expression Language) expressions to evaluate requests and can be linked to one or more profiles for execution.

Guardrail rule editor showing LLM and MCP target options, input and output phase choices, linked profiles, sampling rate, and timeout

## Rule Properties

| Property | Type | Required | Description |
| - | - | - | - |
| id | integer | Yes | Unique identifier for the rule |
| name | string | Yes | Descriptive name for the rule |
| description | string | No | Explanation of what the rule does |
| enabled | boolean | Yes | Whether the rule is active |
| target | enum | No | Execution boundary: llm (default) or mcp |
| cel_expression | string | Yes | CEL expression for rule evaluation |
| apply_to | enum | Yes | When to apply: input, output, or both. For MCP rules, input means tool arguments and output means the tool result |
| sampling_rate | integer | No | Percentage of requests to evaluate (0-100) |
| timeout | integer | No | Execution timeout in seconds (default: 60) |
| send_all_conversation_turns | boolean | No | true sends all input conversation turns. When false, max_turns_to_send selects the current input plus preceding turns. Omit it to preserve legacy behavior (0 sends all; a positive value limits history). |
| max_turns_to_send | integer | No | Used when send_all_conversation_turns is false: number of preceding conversation turns to include. 0 sends only the current input. |
| exclude_system_prompt | boolean | No | true keeps system messages away from the rule's providers, both as content to check and as conversation context; false (default) sends them. LLM rules only. See Excluding the System Prompt |
| evaluation_mode | enum | No | bundled (default) sends selected turns in one guardrail call; per_turn evaluates each turn in isolation and uses more provider calls |
| stream_replay_event_interval_ms | integer | No | Delay in milliseconds between buffered events after block-capable streaming output guardrails allow the response. 0 sends buffered events immediately; maximum 1000 |
