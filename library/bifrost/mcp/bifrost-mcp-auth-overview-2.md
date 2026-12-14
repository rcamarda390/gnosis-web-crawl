---
title: "MCP Authentication: Server-level vs per-user"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Authentication: Server-level vs per-user."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-overview-3.md
---

# MCP Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Authentication: Server-level vs per-user.

## Server-level vs per-user

| | Server-level (headers, oauth, client_credentials, aws_sigv4) | Per-user (per_user_oauth, per_user_headers) |
| - | - | - |
| Who authenticates | Admin, once at setup | Each end-user, lazily on first tool call |
| Token / key scope | Shared across all requests | Per-identity, per-MCP-server |
| Identity required | No | Yes — Virtual Key, signed-in user, or session ID |
| Where it lives | MCP client config (encrypted at rest) | A separate per-credential row keyed by identity |
| Cross-gateway | Yes | Yes — credential follows the identity |
| Sessions UI | Not surfaced | One row per (identity, MCP) on [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) |
| Revoke | Edit / delete the MCP client | Per-row revoke or "edit values" from the sessions page |

Per-user auth requires every request to carry an identity. See Identity modes below.

[Token Exchange](by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md) (token_exchange) is a third shape that doesn't fit either column cleanly. Like per-user auth, every caller reaches the upstream server under their own identity, but unlike per_user_oauth / per_user_headers, no credential is persisted per caller. Bifrost exchanges the caller's identity-provider token on a cache miss or, on Enterprise, the access token from the caller's own Bifrost sign-in when the request carries none. There's no consent step, no Sessions UI row, and no per-user revoke step. The exchanged token is cached in memory for its own lifetime, as the identity provider sets it (5 minutes when it sets none), so offboarding a user at the identity provider is reflected once that cached token expires, not instantly. It requires identity authentication on every request; a virtual key alone is not sufficient, even one owned by a user.

## Server-level vs per-user (cont. 1)

Connection-state semantics describe a persistent upstream connection, so most of them only apply to server-level clients. Per-user clients don't maintain a persistent upstream connection between calls: each tool call resolves and uses the caller's credential on its own, with nothing held open between calls, so the dashboard links a per-user client to its [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) rows instead of showing a connection state for it. Two lifecycle states are the exception: pending_verification appears for every auth type, and needs_reauth appears for oauth, per_user_oauth, per_user_headers, and token_exchange.

For the full connection-state table, connection-mode (sticky vs. per-call) matrix, and per-auth-type lifecycle walkthroughs, see [Connections, States & Lifecycles →](by-subject/bifrost/mcp/bifrost-mcp-connections.md).

## Pick your auth type

```mermaid theme={null}
flowchart TD
    A[Does the MCP need any auth?] -->|No| N[Use 'none']
    A -->|Yes| B{Same credential for everyone?}
    B -->|Yes| AW{Does the server require AWS IAM?}
    AW -->|Yes| SV[Use 'aws_sigv4']
    AW -->|No| C{OAuth 2.0 provider?}
    B -->|No, each user different| D{Does it trust your SCIM identity provider's issuer?}
    C -->|Yes, a person authorizes| O[Use 'oauth']
    C -->|Yes, Bifrost has its own client| CC[Use 'client_credentials']
    C -->|No, static headers| H[Use 'headers']
    D -->|Yes, first-party/internal server| TE[Use 'token_exchange']
    D -->|No| E{Upstream does OAuth?}
    E -->|Yes| PO[Use 'per_user_oauth']
    E -->|No, just per-user API keys| PH[Use 'per_user_headers']
```

A few common patterns:

* "We have one company GitHub App and everyone uses it" → oauth
* "We use a custom internal MCP with a bearer token" → headers
* "The vendor gave us a client ID and secret for their MCP server, with no sign-in" → client_credentials
* "Our AgentCore Gateway uses IAM authorization, and Bifrost runs on EKS with a role" → aws_sigv4
* "Each user connects to their own Notion workspace" → per_user_oauth
* "Each user has their own API key for an LLM provider's MCP wrapper" → per_user_headers
* "Our own internal MCP server trusts our workforce identity provider" → token_exchange
