---
title: "Messages, tasks, and events"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/messages-and-tasks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Messages, tasks, and events."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-messages-and-tasks-2.md
---

# Messages, tasks, and events

> Source: https://docs.getbifrost.ai/features/agent-gateway/messages-and-tasks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Messages, tasks, and events.

> A quick introduction to A2A messages, tasks, and events, and how to follow them through Bifrost.

This guide introduces the A2A concepts you need to send work to an agent and follow its progress through Bifrost. Start with messages, tasks, and contexts, then learn how to read updates and results.

A message is what you send. A task is the work the agent does in response. A context keeps related work in the same conversation.

For example, you ask a travel agent to plan a trip. It may need your dates before it can finish. That is still one task, even though it takes more than one message.

```mermaid theme={null}
sequenceDiagram
    participant Client as Your application
    participant Agent as Travel agent
    Client->>Agent: Plan a trip to Lisbon
    Agent-->>Client: Task created, input required: How many days?
    Client->>Agent: Make it three days, using the same task ID
    Note over Agent: Task is working
    Agent-->>Client: Task completed with itinerary and file artifacts
```

## Follow the IDs

We used a travel-planner agent for the examples below. To try these request patterns with your own agent, replace the registration name and gateway address, and set BIFROST_VK to a key with access to your registration. Our requests used the JSON-RPC endpoint with x-bf-vk, Content-Type: application/json, and A2A-Version: 1.0 headers.

| ID | What it identifies | When to reuse it |
| - | - | - |
| Message ID | One message | Give each new message its own ID. |
| Task ID | One unit of work | Continue, retrieve, cancel, or subscribe to that task. |
| Context ID | A conversation | Send related work in the same conversation. |
| Bifrost request ID | One gateway operation | Use it to investigate that particular call and its events in Bifrost. |

Message, task, and context IDs belong to A2A. The Bifrost request ID is gateway metadata, separate from the JSON-RPC id used to match a protocol request with its response.

The agent creates and owns task and context IDs. Bifrost preserves them while routing requests. A task ID is also the value you pass as the [agent correlation ID](by-subject/bifrost/features/bifrost-features-agent-gateway-integrating-your-agent.md) on the agent's LLM and MCP requests.

## Read the task state

| State | What to do |
| - | - |
| submitted | The agent has accepted the task. |
| working | Wait for progress, retrieve the task, or subscribe to updates. |
| input-required | Read the agent's message and send the missing information using the same task ID. |
| auth-required | Follow the agent's authentication instructions before continuing. |
| completed | Read the result and artifacts. |
| failed | Inspect the status message and underlying model or tool calls. |
| rejected | The agent declined the work. Read its reason. |
| canceled | The cancellation completed. |

A successful HTTP or JSON-RPC operation can return a task in failed state. The request reached the agent successfully; the work itself failed. Check both the gateway operation status and the task state when debugging.
