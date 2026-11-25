---
title: "Authentication: MCP OAuth Proxy (DCR + Discovery)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/authentication.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Authentication: MCP OAuth Proxy (DCR + Discovery)."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-authentication.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-authentication-2.md
---

# Authentication

> Source: https://mcp-atlassian.soomiles.com/docs/authentication.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Authentication: MCP OAuth Proxy (DCR + Discovery).

## MCP OAuth Proxy (DCR + Discovery)

Enable this when running a remote MCP endpoint that should onboard MCP clients
through the standard OAuth discovery/DCR flow (401 challenge, /.well-known/*,
/register, /authorize, /token, callback).

```bash theme={null}
ATLASSIAN_OAUTH_PROXY_ENABLE=true
PUBLIC_BASE_URL=https://mcp.example.com/mcp-atlassian
ATLASSIAN_OAUTH_ALLOWED_CLIENT_REDIRECT_URIS=http://localhost:*,http://127.0.0.1:*,https://chatgpt.com/connector_platform_oauth_redirect
ATLASSIAN_OAUTH_ALLOWED_GRANT_TYPES=authorization_code,refresh_token
ATLASSIAN_OAUTH_REQUIRE_CONSENT=true
```

> [!NOTE]
>
> This mode is opt-in. Existing API token, PAT, and header-based OAuth flows continue
> to work without enabling the proxy.

> [!WARNING]
>
> The callback configured in ATLASSIAN_OAUTH_REDIRECT_URI is for the upstream
> Atlassian identity provider, not a dynamically registered MCP client. A DCR
> client's redirect_uri must be different from this OAuth proxy IdP callback.
> Registration is rejected with invalid_redirect_uri if the two callbacks collide,
> preventing a callback loop.

## Bring Your Own Token (BYOT)

If you manage OAuth tokens externally (e.g., through a central identity provider):

```bash theme={null}
ATLASSIAN_OAUTH_CLOUD_ID=your_cloud_id
ATLASSIAN_OAUTH_ACCESS_TOKEN=your_pre_existing_access_token
```

> [!WARNING]
>
> Token refresh is your responsibility - the server does not handle it for BYOT.

## Multi-Cloud OAuth

For multi-tenant applications where users provide their own OAuth tokens:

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

See [HTTP Transport](by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport.md) for more details on multi-user authentication.
