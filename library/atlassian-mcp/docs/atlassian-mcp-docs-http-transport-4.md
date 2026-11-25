---
title: "HTTP Transport: Restrict Request-Supplied URLs (cont. 1)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/http-transport.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use HTTP Transport: Restrict Request-Supplied URLs (cont. 1)."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport-3.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport-5.md
---

# HTTP Transport

> Source: https://mcp-atlassian.soomiles.com/docs/http-transport.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HTTP Transport: Restrict Request-Supplied URLs (cont. 1).

## Restrict Request-Supplied URLs (cont. 1)

While the address check threads are all busy, a request gets 503 with
Retry-After; retry it shortly. In external auth mode the URL header is
checked when a tool runs, so the same case gives a tool error with the same
text as the 503 body: Server busy checking request URLs; retry shortly.
Retry the tool call.

A streamable-http or SSE session can be used only with the credential that
opened it. A request with other credentials on that session gets
404 Session not found, which tells MCP clients to open a new session. With
header credentials this includes a new Bearer token after a refresh. With the
built-in OAuth proxy a refreshed login keeps its sessions.

## Server Setup for Multi-User

1. Run OAuth Setup (if using OAuth)

```bash theme={null}
# Using uvx
uvx mcp-atlassian --oauth-setup -v

# Or using Docker
docker run --rm -i \
  -p 8080:8080 \
  -v "${HOME}/.mcp-atlassian:/home/app/.mcp-atlassian" \
  ghcr.io/sooperset/mcp-atlassian:latest --oauth-setup -v
```

2. Start HTTP Server

```bash theme={null}
# Using uvx (with env vars set)
uvx mcp-atlassian --transport streamable-http --port 9000 -vv

# Or using Docker
docker run --rm -p 9000:9000 \
  --env-file /path/to/your/.env \
  ghcr.io/sooperset/mcp-atlassian:latest \
  --transport streamable-http --port 9000 -vv
```

3. Configure Environment

```bash theme={null}
JIRA_URL=https://your-company.atlassian.net
CONFLUENCE_URL=https://your-company.atlassian.net/wiki
ATLASSIAN_OAUTH_CLIENT_ID=your_oauth_app_client_id
ATLASSIAN_OAUTH_CLIENT_SECRET=your_oauth_app_client_secret
ATLASSIAN_OAUTH_REDIRECT_URI=http://localhost:8080/callback
ATLASSIAN_OAUTH_SCOPE=read:jira-work write:jira-work read:confluence-content.all write:confluence-content offline_access
ATLASSIAN_OAUTH_CLOUD_ID=your_cloud_id_from_setup_wizard
# Optional: enable MCP OAuth proxy + DCR/discovery endpoints
ATLASSIAN_OAUTH_PROXY_ENABLE=true
PUBLIC_BASE_URL=https://mcp.example.com/mcp-atlassian
```

## OAuth Discovery + DCR for MCP Clients

When ATLASSIAN_OAUTH_PROXY_ENABLE=true, the HTTP service exposes OAuth discovery
and DCR endpoints so MCP clients can onboard users through spec-aligned OAuth:

* /.well-known/oauth-protected-resource
* /.well-known/oauth-authorization-server
* POST /register
* GET /authorize
* POST /token
* callback route derived from ATLASSIAN_OAUTH_REDIRECT_URI

Use this for remote clients like ChatGPT/Codex that expect discovery + DCR.

> [!WARNING]
>
> The DCR client's redirect_uri must be different from the OAuth proxy's own IdP
> callback. If a client tries to register the proxy callback as its redirect URI,
> registration is rejected with invalid_redirect_uri to prevent a callback loop.

/register and /authorize answer before any authentication. The proxy bounds
what they store: /authorize rejects a state or redirect_uri longer than
2048 characters, a code_challenge outside 43 to 128 characters, and a body
over 16 KiB. With the default storage, pending logins are kept in memory and
dropped after 15 minutes, so a restart cancels logins in progress. A
registration that never completes a login expires after 24 hours. A client that
has logged in keeps its registration for 90 days, renewed by every login or token
refresh. A removed client gets invalid_client and registers again. The default
file storage deletes expired records at start and, at most once an hour, when a
client registers. The number of registrations has no cap, only these lifetimes,
so put a request rate limit for /register and /authorize on your ingress or
reverse proxy.

## Multi-Cloud Support

For multi-tenant applications where each user connects to their own Atlassian cloud instance:

1. Enable minimal OAuth mode:
   ```bash theme={null}
   # Using uvx
   ATLASSIAN_OAUTH_ENABLE=true uvx mcp-atlassian --transport streamable-http --port 9000

   # Or using Docker
   docker run -e ATLASSIAN_OAUTH_ENABLE=true -p 9000:9000 \
     ghcr.io/sooperset/mcp-atlassian:latest \
     --transport streamable-http --port 9000
   ```

2. Users provide authentication via HTTP headers:
   * Authorization: Bearer <user_oauth_token>
   * X-Atlassian-Cloud-Id: <user_cloud_id>
