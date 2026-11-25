---
title: "Monitor agent usage with OpenTelemetry: Traces (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Monitor agent usage with OpenTelemetry: Traces (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-3.md
---

# Monitor agent usage with OpenTelemetry

> Source: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Monitor agent usage with OpenTelemetry: Traces (cont. 1).

## Traces (cont. 1)

| Attribute | Description |
|---|---|
| gen_ai.operation.name | Always invoke_agent |
| gen_ai.provider.name | Provider (for example, github) |
| gen_ai.agent.name | Agent name (for example, copilot, copilotcli, claude) |
| gen_ai.conversation.id | Conversation session ID |
| gen_ai.request.model | Requested model |
| gen_ai.response.model | Resolved model |
| gen_ai.usage.input_tokens | Total input tokens across the session |
| gen_ai.usage.output_tokens | Total output tokens across the session |
| gen_ai.usage.cache_read.input_tokens | Cache-read input tokens, when available |
| gen_ai.usage.cache_creation.input_tokens | Cache-creation input tokens, when available |
| github.copilot.agent.type | builtin, custom, or plugin |
| github.copilot.git.repository | Repository remote URL, when in a Git repo |
| github.copilot.git.branch | Active branch, when in a Git repo |
| github.copilot.git.commit_sha | Current commit, when in a Git repo |
| github.copilot.github.org | GitHub org owner, for GitHub remotes only |
| copilot_chat.repo.remote_url | Legacy. Prefer github.copilot.git.repository |
| copilot_chat.repo.head_branch_name | Legacy. Prefer github.copilot.git.branch |
| copilot_chat.repo.head_commit_hash | Legacy. Prefer github.copilot.git.commit_sha |
| copilot_chat.turn_count | LLM round-trips in this session |
| error.type | Error class, on failure |
| gen_ai.input.messages | Full prompt messages (content capture only) |
| gen_ai.output.messages | Full response messages (content capture only) |
| gen_ai.tool.definitions | Tool schemas (content capture only) |

#### chat span

One span per LLM API call.

## Traces (cont. 2)

| Attribute | Description |
|---|---|
| gen_ai.operation.name | Always chat |
| gen_ai.provider.name | Provider name |
| gen_ai.request.model | Requested model |
| gen_ai.response.model | Resolved model |
| gen_ai.response.finish_reasons | Stop reasons (for example, ["stop"]) |
| gen_ai.request.max_tokens | Max output tokens |
| gen_ai.request.temperature | Temperature, when set |
| gen_ai.request.top_p | Top-p, when set |
| gen_ai.usage.input_tokens | Input tokens for this call |
| gen_ai.usage.output_tokens | Output tokens for this call |
| gen_ai.usage.cache_read.input_tokens | Cache-read input tokens, when available |
| gen_ai.usage.cache_creation.input_tokens | Cache-creation input tokens, when available |
| gen_ai.usage.reasoning.output_tokens | Reasoning tokens, when available |
| gen_ai.usage.reasoning_tokens | Legacy. Prefer gen_ai.usage.reasoning.output_tokens |
| copilot_chat.time_to_first_token | Time to first SSE token (milliseconds) |
| server.address | API hostname |
| error.type | Error class, on failure |

#### execute_tool span

One span per tool invocation.
