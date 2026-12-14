---
title: "Connections, States & Lifecycles: Lifecycle: per-user (per_user_oauth, per_user_headers, token_exchange)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connections.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connections, States & Lifecycles: Lifecycle: per-user (per_user_oauth, per_user_headers, token_exchange)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connections.md
  - by-subject/bifrost/mcp/bifrost-mcp-connections-4.md
  - by-subject/bifrost/mcp/bifrost-mcp-connections-6.md
---

# Connections, States & Lifecycles

> Source: https://docs.getbifrost.ai/mcp/connections.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connections, States & Lifecycles: Lifecycle: per-user (per_user_oauth, per_user_headers, token_exchange).

## Lifecycle: per-user (per_user_oauth, per_user_headers, token_exchange)

Per-user clients have two entirely separate credential paths, which is the single most important thing to understand about them:

```mermaid theme={null}
flowchart TB
    subgraph Admin["Admin discovery credential (retained once; none with Per-Caller Discovery on)"]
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

Admin discovery credential — exists purely to keep the *advertised tool list* current, independent of any individual user. The steps below apply only while [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) is off. With it on, the client keeps no admin credential: its admin step only verifies the server, there is no periodic refresh, and each caller's tools are discovered with their own credential.

## Lifecycle: per-user (per_user_oauth, per_user_headers, token_exchange) (cont. 1)

1. Bootstrap. An admin submits a sample credential once (POST /verify-headers, POST /verify-exchange, or the complete-oauth callback for per_user_oauth). This is the one and only time a live admin session is required. As a side effect, that credential is retained server-side.
2. Ongoing refresh. AddClient's own synchronous first-discovery pass and the periodic checker's ongoing ticks both reuse the *retained* credential (never a fresh admin login) to keep the tool list current — same content-hash-gated persistence as server-level clients.
3. Repair. If the retained credential itself dies (OAuth refresh fails, or a header schema change flips it to stale), it projects as needs_reauth in the client list — but only when the underlying runtime reading is healthy or unstable; a client sitting in pending_verification or disabled keeps that state instead. Repair is auth-type-specific: POST /verify-headers (headers), POST /verify-exchange (token exchange), or reauthorize → complete-oauth (per_user_oauth).

End-user credential — resolved per caller, on the actual tool-call path, with no relationship to the admin credential above:

1. A caller's request carries an identity (VK, signed-in user, or session ID — see [Identity modes](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md)).
2. Bifrost looks up that identity's own stored credential for this MCP client. Found and active → the call proceeds transparently. Missing or stale → an mcp_auth_required payload with an auth URL is returned instead of executing the tool.
3. The caller completes their own auth (OAuth consent, or submitting header values) once; every later call resolves transparently from then on.

## Lifecycle: per-user (per_user_oauth, per_user_headers, token_exchange) (cont. 2)

> [!WARNING]
>
> Because these two paths are independent, a per-user client's tool list can go stale (admin credential dead) while every end-user's actual tool calls keep working perfectly, or vice versa — a specific user can be locked out (their own credential expired) while the tool list stays perfectly current for everyone else. Don't assume needs_reauth on a per-user client means anyone is blocked; check which credential it actually refers to.
