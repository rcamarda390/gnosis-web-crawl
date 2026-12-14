---
title: "Read Agent Logs"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/observability.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Read Agent Logs."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-observability-2.md
---

# Read Agent Logs

> Source: https://docs.getbifrost.ai/features/agent-gateway/observability.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Read Agent Logs.

> Follow a session into agent operations, stream events, artifacts, model calls, and tool calls.

Start with the conversation, then narrow down to the task and operation that needs attention. Observability → Agent Logs shows the traffic Bifrost handled for your registered agents.

## Find the request

1. Choose a time window that includes the request.
2. Filter by agent, status, task state, or caller. Enterprise deployments also expose the available user, project, team, customer, and business-unit filters according to your access.
3. Open an operation to inspect its details, or use session grouping to follow the conversation.

Search matches log metadata such as agent, operation, IDs, and errors. It does not search the contents of every message or artifact.

For these screenshots, we sent two questions to our research agent in one conversation and ran a separate travel-agent example. Your logs will contain your own agents, messages, and IDs.

Agent Logs showing two research messages in the same context

> [!TIP]
>
> Click a displayed ID to filter by it. Right-click it to copy its value. Filters live in the page URL, so you can share a filtered view with someone who has access to those logs.

## Follow a session

Session grouping uses the A2A context ID. A session can contain several tasks and operations, including follow-up messages, task reads, cancellation, and subscriptions.

Open the Agent session to see:

* Operations for the conversation, with stream events beneath their operation.
* LLM Logs for model calls whose session ID matches the context ID.
* MCP Logs for tool calls with that same session ID.

Use each list's pagination controls to continue through longer sessions. Changing the selected tab does not mean all of the conversation's logs have loaded at once. Operations without a context ID, such as initial card discovery, stay as individual rows.

> [accordion] How grouping and filters interact
>
> The Group toggle groups matching request operations by context before paginating the session rows. A filter still applies inside those groups, so the displayed operation count can describe only the matching portion of a conversation. Stream events do not increase that operation count.

To connect model and tool calls, your agent must [send the correlation headers](by-subject/bifrost/features/bifrost-features-agent-gateway-integrating-your-agent.md). The gateway cannot infer those IDs from a separate model request.

> [tab] Operations
>
> We opened our research session to see both requests and the agent's responses in one conversation.
>
> A research session with two operations, eight LLM calls, and two MCP calls

> [tab] LLM Logs
>
> We selected LLM Logs on the same session. Its eight model calls span both research requests, with latency, tokens, and cost for each call.
>
> Eight model calls linked to the research session

> [tab] MCP Logs
>
> We selected MCP Logs to see the session's two Context7 tool calls, which resolved the library and retrieved its documentation.
>
> Two Context7 tool calls linked to the research session
