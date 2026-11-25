---
title: "Monitor agent usage with OpenTelemetry: Traces (cont. 3)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Monitor agent usage with OpenTelemetry: Traces (cont. 3)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents-4.md
---

# Monitor agent usage with OpenTelemetry

> Source: https://code.visualstudio.com/docs/agents/guides/monitoring-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Monitor agent usage with OpenTelemetry: Traces (cont. 3).

## Traces (cont. 3)

| Attribute | Description |
|---|---|
| gen_ai.operation.name | Always execute_tool |
| gen_ai.tool.name | Tool name (for example, readFile) |
| gen_ai.tool.type | function or extension (MCP tools) |
| gen_ai.tool.call.id | Tool call identifier |
| github.copilot.tool.parameters.edit_type | For edit tools: create, update, str_replace, or insert |
| github.copilot.tool.parameters.skill_name | For skill invocations |
| github.copilot.tool.parameters.mcp_server_name_hash | For MCP tools: SHA-256 of the server name |
| github.copilot.tool.parameters.mcp_tool_name | For MCP tools: invoked tool name |
| github.copilot.tool.parameters.command | For shell tools (content capture only, truncated) |
| github.copilot.tool.parameters.file_path | For file tools (content capture only) |
| github.copilot.tool.parameters.mcp_server_name | For MCP tools (content capture only) |
| error.type | Error class, on failure |
| gen_ai.tool.call.arguments | Tool input arguments (content capture only) |
| gen_ai.tool.call.result | Tool output (content capture only) |

#### execute_hook span

One span per hook execution (for example, PreToolUse, Stop).

| Attribute | Description |
|---|---|
| gen_ai.operation.name | Always execute_hook |
| github.copilot.hook.decision | pass, block, or non_blocking_error |
| github.copilot.hook.duration | Hook execution duration (seconds) |
| github.copilot.hook.tool_names | Tools the hook is scoped to, as a JSON array |
| copilot_chat.hook_type | Hook event (for example, PreToolUse) |
| copilot_chat.hook_result_kind | success, error, or non_blocking_error |
| copilot_chat.hook_input | Hook input payload (truncated) |
| copilot_chat.hook_output | Hook stdout, on success (truncated) |
| error.type | Error class, on failure |

## Metrics

GenAI semantic-convention metrics:

| Metric | Type | Description |
|---|---|---|
| gen_ai.client.operation.duration | Histogram | LLM API call duration (seconds) |
| gen_ai.client.token.usage | Histogram | Token counts (input and output) |

Extension-specific metrics:

| Metric | Type | Description |
|---|---|---|
| copilot_chat.tool.call.count | Counter | Tool invocations by name and success |
| copilot_chat.tool.call.duration | Histogram | Tool execution latency (milliseconds) |
| copilot_chat.agent.invocation.duration | Histogram | Agent end-to-end duration (seconds) |
| copilot_chat.agent.turn.count | Histogram | LLM round-trips per agent invocation |
| copilot_chat.session.count | Counter | Chat sessions started |
| copilot_chat.time_to_first_token | Histogram | Time to first SSE token (seconds) |

Agent activity and outcome metrics track agentic code changes across supported surfaces, including inline chat and agent sessions:

## Metrics (cont. 1)

| Metric | Type | Description |
|---|---|---|
| copilot_chat.edit.acceptance.count | Counter | Edit accept and reject decisions (inline chat, chat editing, hunk-level) |
| copilot_chat.chat_edit.outcome.count | Counter | File-level chat editing session outcomes (accepted, rejected, saved) |
| copilot_chat.lines_of_code.count | Counter | Lines of code added or removed by accepted agent edits |
| copilot_chat.edit.survival.four_gram | Histogram | 4-gram text similarity survival score (0-1) |
| copilot_chat.edit.survival.no_revert | Histogram | No-revert survival score (0-1) |
| copilot_chat.user.action.count | Counter | User engagement actions: copy, insert, apply, followup |
| copilot_chat.user.feedback.count | Counter | Thumbs up and thumbs down votes on chat responses |
| copilot_chat.agent.edit_response.count | Counter | Agent edit responses by success or error |
| copilot_chat.agent.summarization.count | Counter | Context summarization outcomes (applied, failed) |
| copilot_chat.pull_request.count | Counter | Pull requests created via the Copilot agent |
| copilot_chat.cloud.session.count | Counter | Cloud and remote agent sessions by partner agent |
| copilot_chat.cloud.pr_ready.count | Counter | Remote agent job PR-ready notifications |

Metrics include attributes for filtering, such as gen_ai.request.model, gen_ai.provider.name, gen_ai.tool.name, copilot_chat.edit.source, and error.type.
