---
title: "Read Agent Logs: Follow model and tool failures"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/observability.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Read Agent Logs: Follow model and tool failures."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-observability.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-observability-2.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-observability-4.md
---

# Read Agent Logs

> Source: https://docs.getbifrost.ai/features/agent-gateway/observability.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Read Agent Logs: Follow model and tool failures.

## Follow model and tool failures

For example, a research task fails while looking up documentation:

1. Open the failed task's agent operation and read its status message.
2. Open MCP Logs and inspect the matching tool call's input, output, and error.
3. Open LLM Logs to see whether the model requested the wrong tool or received an unusable result.
4. Return to the session to check whether a later message retried or continued the work.

A successful A2A response can contain a failed task. The operation's Success status describes the protocol response; read the returned task state in the conversation to see whether the agent's work succeeded. Where a row records a task state, the Task state filter helps narrow the results; a SendMessage request row may not record its returned task state in that filter field.

> [accordion] See the task's model calls
>
> We selected LLM Logs on our research task's operation. The five model calls below carry that task's correlation ID.
>
> Five model calls correlated to one research task

> [accordion] See the task's tool calls
>
> We selected MCP Logs on the same operation. These two Context7 calls resolved the library and retrieved its documentation.
>
> Two Context7 tool calls correlated to the same research task

> [accordion] See a failed task inside a successful request
>
> We asked our travel agent to plan a trip without available flights. The agent returned an HTTP 200 JSON-RPC response with the task in result, so the operation is logged as Success. The task itself reported failed because no flights were available.
>
> A successful SendMessage operation returning a failed travel task with a reason

## Filter model and tool logs by agent

In LLM Logs or MCP Logs, use Agents to find calls associated with a registered agent's conversations. This matches each call's session ID against context IDs recorded in Agent Logs for that agent and time window.

Use Session ID to follow one conversation, or Agent correlation ID to narrow to one A2A task. Enter the task ID itself for that correlation filter.

> [!NOTE]
>
> The Agents filter is conversation-based. If several agents share the same context ID, it can include their calls from that conversation. Calls without x-bf-session-id cannot join this filter, even if they have a task correlation header. The selected time window must include the corresponding Agent Logs too.

## Export to observability connectors

Agent Gateway operations use the same observability connectors configured for LLM and MCP traffic. Configure the destination once, then use its A2A fields or metrics to find agent operations.

Exports cover GetAgentCard, GetExtendedAgentCard, SendMessage, SendStreamingMessage, GetTask, ListTasks, CancelTask, SubscribeToTask, CreateTaskPushNotificationConfig, GetTaskPushNotificationConfig, ListTaskPushNotificationConfigs, DeleteTaskPushNotificationConfig, push_notification, and push_delivery. Each push-delivery retry is a separate operation, so failed attempts remain visible even when a later attempt succeeds.
