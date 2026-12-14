---
title: "Guardrails: Rules (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Guardrails: Rules (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails-10.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails-12.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Guardrails: Rules (cont. 2).

## Rules (cont. 2)

| Field | Required | Description |
| - | - | - |
| input_timing | No | pre_call (default) finishes the input check before the request is sent; parallel runs it alongside the LLM call and enforces only blocks. parallel requires an LLM rule with apply_to input or both |
| fail_closed | No | true blocks traffic when one of the rule's providers errors, times out, or returns an invalid or partial result; false (default) lets it through and logs the failure. See [Provider Failures](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |
| provider_config_ids | No | Provider ids to invoke when this rule matches, in execution order. See [Profile Execution Order](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |
| profile_execution_mode | No | independent (default) gives every provider the original payload; chained gives each provider the payload as earlier ones redacted or transformed it. See [Chained Profile Execution](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) |

send_all_conversation_turns, max_turns_to_send, exclude_system_prompt, evaluation_mode, stream_replay_event_interval_ms, and output_mode configure LLM conversation and streaming behavior. They do not change MCP tool execution behavior.

## Rules (cont. 3)

```yaml theme={null}
bifrost:
  guardrails:
    rules:
      - id: 101
        name: "block-secrets-input"
        description: "Block prompts containing API keys"
        enabled: true
        target: "llm"
        cel_expression: "true"
        apply_to: "input"
        sampling_rate: 100
        timeout: 10
        provider_config_ids: [1]

      - id: 102
        name: "azure-output-gpt4o"
        description: "Scan GPT-4o responses"
        enabled: true
        target: "llm"
        cel_expression: "model == 'gpt-4o'"
        apply_to: "output"
        sampling_rate: 100
        timeout: 15
        send_all_conversation_turns: false
        max_turns_to_send: 8
        evaluation_mode: per_turn
        stream_replay_event_interval_ms: 25
        provider_config_ids: [3]

      - id: 103
        name: "grayswan-openai-input"
        enabled: true
        target: "llm"
        cel_expression: "provider == 'openai'"
        apply_to: "input"
        sampling_rate: 50
        timeout: 20
        provider_config_ids: [5]

      - id: 104
        name: "strict-team-check"
        enabled: true
        target: "llm"
        cel_expression: "team == 'team-platform'"
        apply_to: "both"
        sampling_rate: 100
        timeout: 30
        provider_config_ids: [1, 3]   # multiple providers run in parallel

      - id: 105
        name: "protect-github-issue-creation"
        enabled: true
        target: "mcp"
        cel_expression: "mcp_client == 'github' && mcp_tool == 'create_issue'"
        apply_to: "input"
        sampling_rate: 100
        timeout: 10
        provider_config_ids: [1]
```
