---
title: "Connections, States & Lifecycles: Lifecycle: sticky server-level (needs_session_stickiness: true, or sse/stdio) (cont. 1"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connections.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connections, States & Lifecycles: Lifecycle: sticky server-level (needs_session_stickiness: true, or sse/stdio) (cont. 1."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connections.md
  - by-subject/bifrost/mcp/bifrost-mcp-connections-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-connections-5.md
---

# Connections, States & Lifecycles

> Source: https://docs.getbifrost.ai/mcp/connections.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connections, States & Lifecycles: Lifecycle: sticky server-level (needs_session_stickiness: true, or sse/stdio) (cont. 1.

## Lifecycle: sticky server-level (needs_session_stickiness: true, or sse/stdio) (cont. 1)

* Connect happens once at AddClient (boot, or client creation) and again on every reconnect. For http and sse, reconnects are [make-before-break](https://docs.getbifrost.ai/mcp/gateway.md#reconnection-behavior): the old connection keeps serving until the new one is ready, so token rotation never causes downtime. stdio and in-process clients close first instead, because two subprocesses would double resource use and clash over anything held exclusively.
* unstable is purely informational: a network blip doesn't stop tool calls, and the client recovers with no human involvement. Two things heal it. A failed periodic check reconnects the connection it just failed to probe, so a session the server expired, a dropped SSE stream, or a stdio server whose process exited is replaced on the next check rather than probed forever. And a tool call that fails because the session is gone triggers the same reconnect immediately, usually retrying the caller's own request on the healed connection (see [Auth failure recovery](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md), which covers both cases).
* needs_reauth is a hard gate specifically for server-level clients: the periodic checker stops retrying entirely (retrying against a known-dead credential is pointless), and tool calls are refused outright rather than attempted. Recovery is [POST /api/mcp/client/{id}/reauthorize](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) (also covers oauth; headers/none credentials don't expire the same way, so this state is effectively OAuth-only in practice for server-level clients).
* If the server announces changes to its tools, prompts or resources, Bifrost refreshes it straight away, without waiting for the next periodic check. See [Dynamic Tool Discovery](by-subject/bifrost/mcp/bifrost-mcp-overview.md).

## Lifecycle: sticky server-level (needs_session_stickiness: true, or sse/stdio) (cont. 2)

* Every discovered tool list — from the initial connect and from every periodic refresh — persists to the DB, gated on the tool list actually having changed (no write on an unchanged tick), so a restart doesn't lose anything a running instance had already discovered.

## Lifecycle: per-call server-level (needs_session_stickiness: false/omitted, http only)

```mermaid theme={null}
flowchart LR
    A[Create] --> B[Synchronous first discovery]
    B -->|success| C[healthy, 0+ tools]
    B -->|failure| D[unstable]
    C -->|periodic re-discovery ticks| C
    D -->|periodic re-discovery succeeds| C
    D -->|periodic re-discovery fails| D
```

* No persistent connection ever exists — every tool call dials fresh and closes immediately after. There's nothing to reconnect (POST /reconnect returns 400 for this mode), and needs_reauth doesn't apply here (there's no single connection credential to die — headers/none/oauth per-call clients cycle through a fresh credential resolution on every call).
* AddClient runs a synchronous first discovery pass if no tools are already known (e.g. from a prior successful discovery persisted to the DB) — without this, a client would sit at healthy/0-tools until the periodic checker's slow first tick, which can be minutes away for an already-healthy client.
* With no open connection, Bifrost cannot hear a server announce a change. The tool list can be up to one tool sync interval behind; set needs_session_stickiness: true if you need changes sooner.
* The periodic checker's ongoing ticks are the *only* thing revisiting this client afterward — same content-hash gating as the sticky case, so an unchanged tool list doesn't cause a write.
