---
title: "Overview: Rule Properties"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Rule Properties."
relates_to: ["bifrost-enterprise-guardrails", "bifrost-enterprise-guardrails-5", "bifrost-enterprise-guardrails-7"]
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Rule Properties.

## Rule Properties

| Property | Type | Required | Description |
| - | - | - | - |
| `id` | integer | Yes | Unique identifier for the rule |
| `name` | string | Yes | Descriptive name for the rule |
| `description` | string | No | Explanation of what the rule does |
| `enabled` | boolean | Yes | Whether the rule is active |
| `target` | enum | No | Execution boundary: `llm` (default) or `mcp` |
| `cel_expression` | string | Yes | CEL expression for rule evaluation |
| `apply_to` | enum | Yes | When to apply: `input`, `output`, or `both`. For MCP rules, input means tool arguments and output means the tool result |
| `sampling_rate` | integer | No | Percentage of requests to evaluate (0-100) |
| `timeout` | integer | No | Execution timeout in seconds (default: 60) |
| `send_all_conversation_turns` | boolean | No | `true` sends all input conversation turns. When `false`, `max_turns_to_send` selects the current input plus preceding turns. Omit it to preserve legacy behavior (`0` sends all; a positive value limits history). |
| `max_turns_to_send` | integer | No | Used when `send_all_conversation_turns` is `false`: number of preceding conversation turns to include. `0` sends only the current input. |
| `evaluation_mode` | enum | No | `bundled` (default) sends selected turns in one guardrail call; `per_turn` evaluates each turn in isolation and uses more provider calls |
| `stream_replay_event_interval_ms` | integer | No | Delay in milliseconds between buffered events after block-capable streaming output guardrails allow the response. `0` sends buffered events immediately; maximum `1000` |
| `provider_config_ids` | array | No | IDs of profiles to use for evaluation |

## Creating Rules

<Tabs group="rules-config">
  <Tab title="Web UI">
    1. **Navigate to Rules**
       * Go to **Guardrails** > **Configuration**
       * Click **Add Rule**

    <Frame>
      <img src="https://mintcdn.com/bifrost/ybRKIoKPYjpUizJp/media/guardrails/cel-rule-builder.png?fit=max&auto=format&n=ybRKIoKPYjpUizJp&q=85&s=3165107aefebd8a18f9377e21172e2e3" alt="Guardrail rules list showing configured rules with status and actions" width="1888" height="1336" data-path="media/guardrails/cel-rule-builder.png" />
    </Frame>

    2. **Configure Rule Settings**

    **Basic Information:**

    * **Name**: Enter a descriptive name (e.g., "Block PII in Prompts")
    * **Description**: Explain the rule's purpose
    * **Enabled**: Toggle to activate the rule
    * **Target**: Choose **LLM** or **MCP**. LLM is the default for existing rules

    **Evaluation Settings:**

    * **Apply To**: Select when to apply the rule
      * `input` - Validate incoming prompts for LLM rules or tool arguments for MCP rules
      * `output` - Validate LLM responses or MCP tool results
      * `both` - Validate both phases
    * **CEL Expression**: Define the validation logic
    * **Sampling Rate**: Set percentage of requests to evaluate (default: 100%)
    * **Timeout**: Set maximum execution time in seconds (default: 60)

    3. **Link Profiles**
       * Select one or more profiles to use for evaluation
       * Bifrost evaluates linked profiles in their configured order and stops that rule when a profile intervenes or fails

    4. **Save and Test**
       * Click **Save Rule**
       * Use the **Test** button to validate with sample content
  </Tab>

  <Tab title="API">
    The HTTP API uses camelCase field names (`celExpression`, `applyTo`, `samplingRate`, `selectedGuardrailProfiles`). The `target` field remains lowercase and accepts `llm` or `mcp`. Profiles are referenced as `"<provider-type>:<config-id>"` strings (for example, `"regex:1"`, `"patronus-ai:6"`).
