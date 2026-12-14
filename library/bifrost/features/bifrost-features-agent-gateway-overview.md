---
title: "Agent Gateway"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Agent Gateway."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-overview-2.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/features/agent-gateway/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Agent Gateway.

> Put Bifrost between your applications and agents to manage access, route requests, and follow their work.

An application asks your research agent a question. The agent calls a model, looks up documentation with an MCP tool, and returns an answer. As you add agents and callers, you need a place to control who can call each agent and investigate what happened.

Agent Gateway puts Bifrost on that path. Register an existing agent, give callers its Bifrost endpoint, and inspect its requests in Agent Logs.

```mermaid theme={null}
flowchart LR
    App["Your application"] -->|A2A| Gateway["Bifrost Agent Gateway<br/>Access checks and logs"]
    Gateway -->|A2A| Agent["Your agent<br/>Tasks and artifacts"]
    Agent -->|"Model and tool calls"| Models["Bifrost LLM / MCP gateway"]
```

## Agent Gateway and A2A

Agent Gateway manages agent registrations, access, credential forwarding, push callbacks, and observability in Bifrost.

[Agent2Agent](https://a2a-protocol.org/latest/) is the protocol your application and agent use to communicate. Agent Gateway currently supports A2A.

You will meet a few A2A terms as you register and call your agent:

| Term | Think of it as |
| - | - |
| Agent card | The agent's directory entry. It describes its endpoints, skills, capabilities, and authentication. |
| Message | Something a user or agent says, with text, files, or structured data. |
| Task | A unit of work, such as researching a library. It has an ID and a state. |
| Context | The conversation that connects related work. Its ID becomes the session you inspect in Bifrost. |
| Artifact | An output of the work, such as a report or file. |

See [Messages, tasks, and events](by-subject/bifrost/features/bifrost-features-agent-gateway-messages-and-tasks.md) for the A2A lifecycle.

## Start with one agent

1. [Register your first agent](by-subject/bifrost/features/bifrost-features-agent-gateway-registration.md) using its agent card URL.
2. Set the [public base URL](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md) to enable gateway operations.
3. Configure [Agent access](by-subject/bifrost/features/bifrost-features-agent-gateway-access-control.md).
4. Send requests to the Bifrost endpoint, then [Read Agent Logs](by-subject/bifrost/features/bifrost-features-agent-gateway-observability.md).

> [card] [Register your first agent](by-subject/bifrost/features/bifrost-features-agent-gateway-registration.md)
>
> Fetch its card, configure authentication, and copy its gateway endpoint.

> [card] [Connect model and tool calls](by-subject/bifrost/features/bifrost-features-agent-gateway-integrating-your-agent.md)
>
> Forward the caller's credentials and attach the two correlation headers.

> [card] [Push notifications](by-subject/bifrost/features/bifrost-features-agent-gateway-push-notifications.md)
>
> Keep callbacks routed through Bifrost and manage their configuration.

> [card] [Read Agent Logs](by-subject/bifrost/features/bifrost-features-agent-gateway-observability.md)
>
> Follow a session into its tasks, stream events, LLM calls, and MCP calls.

## Use the transport your client needs

Bifrost supports JSON-RPC, REST, and gRPC. The client-facing transport and the agent-facing transport can differ. A client can call Bifrost over JSON-RPC while Bifrost calls your agent over gRPC.

See [Gateway settings and transports](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md) for endpoints, gRPC deployment, config.json, and Helm examples.

Read [Transport selection and recovery](by-subject/bifrost/features/bifrost-features-agent-gateway-transports-and-recovery.md) for upstream preference and recovery from endpoint or stream failures.
