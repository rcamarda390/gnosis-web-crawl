---
title: "Connections, States & Lifecycles: Lifecycle: sticky server-level (`needs_session_stickiness: true`, or `sse`/`stdio`)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connections.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Connections, States & Lifecycles: Lifecycle: sticky server-level (`needs_session_stickiness: true`, or `sse`/`stdio`)."
relates_to: ["bifrost-mcp-connections", "bifrost-mcp-connections-3", "bifrost-mcp-connections-5"]
---

# Connections, States & Lifecycles

> Source: https://docs.getbifrost.ai/mcp/connections.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Connections, States & Lifecycles: Lifecycle: sticky server-level (`needs_session_stickiness: true`, or `sse`/`stdio`).

## Lifecycle: sticky server-level (`needs_session_stickiness: true`, or `sse`/`stdio`)

```mermaid theme={null}
flowchart LR
    A[Create] --> B[Connect]
    B -->|success| C[healthy]
    B -->|failure, transient| D[unstable]
    C -->|periodic check fails, transient| D
    D -->|periodic check succeeds| C
    D -->|credential dead, no silent recovery| E[needs_reauth]
    C -->|credential dead| E
    E -->|admin reauthorizes| B
```

* **Connect** happens once at `AddClient` (boot, or client creation) and again on every reconnect. Reconnects are [make-before-break](./gateway#reconnection-behavior): the old connection keeps serving until the new one is ready, so token rotation never causes downtime.
* **`unstable`** is purely informational — a network blip doesn't stop tool calls, and the client self-heals on the next successful check with no human involvement.
* **`needs_reauth`** is a hard gate specifically for server-level clients: the periodic checker stops retrying entirely (retrying against a known-dead credential is pointless), and tool calls are refused outright rather than attempted. Recovery is [`POST /api/mcp/client/{id}/reauthorize`](./auth/oauth#reauthorization) (also covers `oauth`; `headers`/`none` credentials don't expire the same way, so this state is effectively OAuth-only in practice for server-level clients).
* Every discovered tool list — from the initial connect and from every periodic refresh — persists to the DB, gated on the tool list actually having changed (no write on an unchanged tick), so a restart doesn't lose anything a running instance had already discovered.

***

## Lifecycle: per-call server-level (`needs_session_stickiness: false`/omitted, `http` only)

```mermaid theme={null}
flowchart LR
    A[Create] --> B[Synchronous first discovery]
    B -->|success| C[healthy, 0+ tools]
    B -->|failure| D[unstable]
    C -->|periodic re-discovery ticks| C
    D -->|periodic re-discovery succeeds| C
    D -->|periodic re-discovery fails| D
```

* No persistent connection ever exists — every tool call dials fresh and closes immediately after. There's nothing to reconnect (`POST /reconnect` returns `400` for this mode), and `needs_reauth` doesn't apply here (there's no single connection credential to die — `headers`/`none`/`oauth` per-call clients cycle through a fresh credential resolution on every call).
* `AddClient` runs a **synchronous** first discovery pass if no tools are already known (e.g. from a prior successful discovery persisted to the DB) — without this, a client would sit at `healthy`/0-tools until the periodic checker's slow first tick, which can be minutes away for an already-`healthy` client.
* The periodic checker's ongoing ticks are the *only* thing revisiting this client afterward — same content-hash gating as the sticky case, so an unchanged tool list doesn't cause a write.

***

## Lifecycle: per-user (`per_user_oauth`, `per_user_headers`, `token_exchange`)

Per-user clients have **two entirely separate credential paths**, which is the single most important thing to understand about them:

```mermaid theme={null}
flowchart TB
    subgraph Admin["Admin discovery credential (retained once)"]
        A1[Bootstrap verify: admin submits sample credential] --> A2[Credential retained]
        A2 --> A3[AddClient / periodic checker: refreshes the server's advertised tool list]
        A3 -->|credential dies| A4[needs_reauth projection]
        A4 -->|admin repairs| A2
    end
    subgraph User["End-user credential (per caller, lazy)"]
        U1[Caller's first tool call] -->|no credential yet| U2[mcp_auth_required + auth URL]
        U2 --> U3[User completes their own auth]
        U3 --> U4[Credential stored, keyed to identity]
        U4 --> U5[Every later call: resolved transparently]
    end
```

**Admin discovery credential** — exists purely to keep the *advertised tool list* current, independent of any individual user:
