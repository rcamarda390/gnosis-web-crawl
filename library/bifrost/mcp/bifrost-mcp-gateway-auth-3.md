---
title: "Gateway Authentication: Identity Modes at Consent"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway Authentication: Identity Modes at Consent."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-4.md
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway Authentication: Identity Modes at Consent.

## Identity Modes at Consent

During the consent step, Bifrost shows the user how they can identify themselves. The page header names the connecting client — for example "Claude Code wants to connect" — and offers the modes available for your deployment:

MCP OAuth consent page with identity options

Check the application before you continue. The page also shows:

* Where the sign-in returns to: the host and full address of the client's callback.
* Who published the client: for a client using a metadata document, Published by names the host of its document. The name in the page header comes from that document.
* A local-only warning: when a client's callback is only on your own computer, the page warns that its name cannot be verified, since any app running locally could use it.

MCP OAuth consent page showing the document host and callback

| Mode | Binds the grant to | Availability |
| - | - | - |
| Virtual key | A virtual key you paste on the consent page | Always available |
| Session | A server-minted, anonymous session identity | Only when enforce_auth_on_inference is false and the person consenting is signed in to Bifrost (dashboard session or SSO user) |
| User | Your signed-in dashboard user | Requires SSO / SCIM |

## Identity Modes at Consent (cont. 1)

* Virtual key carries the same governance (budgets, rate limits, tool scoping) the key already has — the JWT simply represents that key.
* Session is an anonymous identity for development and open deployments. Because the grant itself carries no identity, Bifrost only lets a signed-in person hand it out: the consent page offers session mode when the browser has a valid dashboard session (or an SSO user), and PUT /api/oauth2/consent/flows/{id} answers 401 to a session-mode submit that arrives with only the consent link's token. Running with dashboard auth disabled does not count as being signed in. Session mode is unavailable altogether once enforce_auth_on_inference is on.
* User binds the grant to the authenticated person, so per-user upstream tool authorizations unify under one identity. It is also the only consent mode that reaches [Token Exchange](by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md) servers, which exchange the access token from the user's Bifrost sign-in. It needs the user's own sign-in: a request authenticated with a management API key cannot complete it.

> [!NOTE]
>
> User mode requires SSO/SCIM (enterprise). When no identity provider is configured, the consent page offers virtual key mode, plus session mode when the consenting person is signed in to the dashboard.

## Configuration

> [tab] Web UI
>
> 1. When using both or oauth, first open Config → Security and set the OAuth Issuer URL (required, since otherwise the issuer would be derived from the unauthenticated request Host header). It lives under Security because Cross App Access uses the same issuer. If users' browsers reach Bifrost on a different hostname from your MCP clients, also set Browser URL there (see MCP clients and browsers on different hostnames). Click Save Changes.
> 2. Open Config and go to the MCP settings.
> 3. Set MCP Server Auth Mode to headers, both, or oauth.
> 4. When using both or oauth, set the Authorization Code and Access Token lifetimes. The issuer is shown read-only, with a link back to Security.
> 5. Click Save.
>
>    MCP server auth mode and OAuth server settings

> [tab] API
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "client_config": {
>       "mcp_server_auth_mode": "both",
>       "oauth2_server_config": {
>         "issuer_url": "https://bifrost.example.com",
>         "auth_code_ttl": 300,
>         "access_token_ttl": 600
>       }
>     }
>   }'
> ```
