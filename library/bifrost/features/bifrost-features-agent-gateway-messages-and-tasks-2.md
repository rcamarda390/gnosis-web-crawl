---
title: "Messages, tasks, and events: Choose how to receive updates"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/messages-and-tasks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Messages, tasks, and events: Choose how to receive updates."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-messages-and-tasks.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-messages-and-tasks-3.md
---

# Messages, tasks, and events

> Source: https://docs.getbifrost.ai/features/agent-gateway/messages-and-tasks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Messages, tasks, and events: Choose how to receive updates.

## Choose how to receive updates

> [tab] One response
>
> Call SendMessage through the agent's Bifrost endpoint:
>
> ```bash theme={null}
> curl http://localhost:8080/agents/a2a/travel-planner/json-rpc \
>   -H "x-bf-vk: $BIFROST_VK" \
>   -H "Content-Type: application/json" \
>   -H "A2A-Version: 1.0" \
>   -d '{
>     "jsonrpc": "2.0",
>     "id": "trip-1",
>     "method": "SendMessage",
>     "params": {
>       "message": {
>         "messageId": "trip-message-1",
>         "role": "user",
>         "parts": [{"text": "Plan a trip to Lisbon."}]
>       }
>     }
>   }'
> ```
>
> Read result.message for a direct reply or result.task for task-based work. For a task, save its id and contextId, then inspect status.state and status.message.
>
> If it is still working, send this body to the same endpoint with the same headers, replacing TASK_ID with the returned task ID:
>
> ```json theme={null}
> {
>   "jsonrpc": "2.0",
>   "id": "trip-status-1",
>   "method": "GetTask",
>   "params": {"id": "TASK_ID"}
> }
> ```
>
> GetTask reads the current snapshot. It does not start another task. When the task completes, read its artifacts.

## Choose how to receive updates (cont. 1)

> [tab] Streaming
>
> Use SendStreamingMessage to receive events as the agent works. You may receive a task, status updates, and artifact updates. Bifrost groups those event records beneath the request in Agent Logs.
>
> Use the SendMessage example above with "method": "SendStreamingMessage" and add -N to curl so it displays events as they arrive. The HTTP response uses server-sent events. Each data: payload contains a JSON-RPC result with a task, statusUpdate, or artifactUpdate.
>
> To observe an existing task, send this body to the same endpoint using curl -N and the same headers:
>
> ```json theme={null}
> {
>   "jsonrpc": "2.0",
>   "id": "trip-subscribe-1",
>   "method": "SubscribeToTask",
>   "params": {"id": "TASK_ID"}
> }
> ```
>
> Disconnecting a stream does not cancel the task. Retrieve the task or use SubscribeToTask to resume observing it. To stop the work, call CancelTask and check the result.

> [tab] Push notifications
>
> After obtaining a task ID, call CreateTaskPushNotificationConfig through the same Bifrost endpoint to register your callback. The agent sends updates to Bifrost, and Bifrost delivers them to your callback. You do not need to hold a stream open. Follow [Push notifications](by-subject/bifrost/features/bifrost-features-agent-gateway-push-notifications.md) for the request body, external URL setup, and callback delivery behavior.

## Continue a task that needs input

For input-required, read task.status.message to learn what is missing. Send another SendMessage request with a new messageId, the returned taskId and contextId, and your answer:

```json theme={null}
{
  "jsonrpc": "2.0",
  "id": "trip-2",
  "method": "SendMessage",
  "params": {
    "message": {
      "messageId": "trip-message-2",
      "taskId": "TASK_ID",
      "contextId": "CONTEXT_ID",
      "role": "user",
      "parts": [{"text": "Make it three days."}]
    }
  }
}
```

To request cancellation, call CancelTask with "params": {"id": "TASK_ID"} and inspect the returned task state. See [Transport selection and recovery](by-subject/bifrost/features/bifrost-features-agent-gateway-transports-and-recovery.md) for stream failure behavior.
