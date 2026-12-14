---
title: "Connect model and tool calls: Verify the connection"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/integrating-your-agent.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connect model and tool calls: Verify the connection."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-integrating-your-agent.md
---

# Connect model and tool calls

> Source: https://docs.getbifrost.ai/features/agent-gateway/integrating-your-agent.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connect model and tool calls: Verify the connection.

## Verify the connection

1. Send a fresh message to your agent through Bifrost.
2. Open that operation in Observability → Agent Logs.
3. Open LLM Logs or MCP Logs to see calls with the matching task ID.
4. Open the Agent session to inspect calls across the context ID.

These tabs appear when matching logs exist and you have permission to read them. If a tab is missing, check the outgoing headers, logging configuration, time window, and caller access before assuming the agent made no calls.

> [accordion] Keep credentials and IDs with asynchronous work
>
> An agent may continue after the inbound HTTP request ends. Store the current task's credential and IDs in its own execution state so later calls use the same caller. Keep them separate across concurrent tasks. Reusing a global mutable header map can attribute one caller's work to another.
>
> For follow-up messages, preserve the context ID. Use the current task's ID for its calls. If the agent starts a different task in the same conversation, the session ID stays the same and the task correlation ID changes.

Next, [Read Agent Logs](by-subject/bifrost/features/bifrost-features-agent-gateway-observability.md) to verify the session, task, model, and tool calls appear together.
