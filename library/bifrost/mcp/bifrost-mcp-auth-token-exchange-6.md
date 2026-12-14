---
title: "Token Exchange (On-Behalf-Of): Setup (cont. 2)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/token-exchange.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Token Exchange (On-Behalf-Of): Setup (cont. 2)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-5.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-7.md
---

# Token Exchange (On-Behalf-Of)

> Source: https://docs.getbifrost.ai/mcp/auth/token-exchange.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Token Exchange (On-Behalf-Of): Setup (cont. 2).

## Setup (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "jira",
>         "connection_type": "http",
>         "connection_string": "https://jira-mcp.internal/mcp",
>         "auth_type": "token_exchange",
>         "token_exchange": {
>           "audience": "api://jira-mcp",
>           "client_id": "env.JIRA_EXCHANGE_CLIENT_ID",
>           "client_secret": "env.JIRA_EXCHANGE_CLIENT_SECRET",
>           "scopes": ["jira.read", "jira.write", "offline_access"]
>         },
>         "tools_to_execute": ["*"]
>       }
>     ]
>   }
> }
> ```
>
> audience is always required. client_id is required unless use_idp_credentials is true, in which case client_id/client_secret are ignored and the exchange runs as your SSO login application instead — required for Microsoft Entra ID:
>
> ```json theme={null}
> "token_exchange": {
>   "audience": "<entra-resource-app-client-id>",
>   "use_idp_credentials": true
> }
> ```
>
> client_id and client_secret support env.VAR_NAME and vault.path references — plain values also work (encrypted at rest, redacted in API responses).
>
> At boot the client lands in pending_verification state. From the MCP Gateway UI, open the client and click Verify as me — see Verification below.
>
> > [!NOTE]
> >
> > token_exchange cannot be combined with a dual_credential_conflict_behavior of error: token exchange relies on requests that may carry both an identity token and a virtual key, and error would reject exactly those requests. Creating a token_exchange client while the behavior is error (or switching the behavior to error while one exists) is rejected — see [Dual-credential behavior](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md) for the setting.

## How it works

```mermaid theme={null}
sequenceDiagram
    participant U as Caller
    participant B as Bifrost
    participant I as Identity Provider
    participant M as Upstream MCP Server

    U->>B: Tool call, with an IdP token or a Bifrost sign-in
    B->>B: Cache lookup for (identity, mcp_client)
    alt cache miss
        B->>I: Exchange the IdP token, or the sign-in's access token, for audience
        I-->>B: Short-lived scoped token
    end
    B->>M: Tool call, Authorization: Bearer <exchanged token>
    M-->>B: Result
    B-->>U: Result
```

1. The caller sends a request carrying their own identity-provider token (Authorization: Bearer <token>), or one authenticated through their own Bifrost sign-in: a dashboard session, a [Bifrost Edge](by-subject/bifrost/edge/bifrost-edge-overview.md) or [Bifrost CLI](by-subject/bifrost/quickstart/bifrost-quickstart-cli-getting-started.md) session, or a user-mode /mcp OAuth token.
2. Bifrost checks its in-memory cache for an exchanged token already minted for this (identity, mcp_client) pair.
3. On a miss, Bifrost exchanges the caller's token at the identity provider's token endpoint, scoped to the client's configured audience. A request without an identity-provider token of its own exchanges the access token from the caller's sign-in, which Bifrost refreshes first when it has expired or is about to.
4. The exchanged token is used on an ephemeral upstream connection for that call only — nothing about it is written to the database.
5. The cache holds the exchanged token until shortly before it expires, so repeat calls from the same caller don't re-exchange every time.
