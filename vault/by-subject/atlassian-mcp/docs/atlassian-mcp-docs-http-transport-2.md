---
title: "HTTP Transport: Server Setup for Multi-User"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/http-transport.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use HTTP Transport: Server Setup for Multi-User."
relates_to: ["atlassian-mcp-docs-http-transport"]
---

# HTTP Transport

> Source: https://mcp-atlassian.soomiles.com/docs/http-transport.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use HTTP Transport: Server Setup for Multi-User.

## Server Setup for Multi-User

<Steps>
  <Step title="Run OAuth Setup (if using OAuth)">
    ```bash theme={null}
    # Using uvx
    uvx mcp-atlassian --oauth-setup -v

    # Or using Docker
    docker run --rm -i \
      -p 8080:8080 \
      -v "${HOME}/.mcp-atlassian:/home/app/.mcp-atlassian" \
      ghcr.io/sooperset/mcp-atlassian:latest --oauth-setup -v
    ```
  </Step>

  <Step title="Start HTTP Server">
    ```bash theme={null}
    # Using uvx (with env vars set)
    uvx mcp-atlassian --transport streamable-http --port 9000 -vv

    # Or using Docker
    docker run --rm -p 9000:9000 \
      --env-file /path/to/your/.env \
      ghcr.io/sooperset/mcp-atlassian:latest \
      --transport streamable-http --port 9000 -vv
    ```
  </Step>

  <Step title="Configure Environment">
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
  </Step>
</Steps>

## OAuth Discovery + DCR for MCP Clients

When `ATLASSIAN_OAUTH_PROXY_ENABLE=true`, the HTTP service exposes OAuth discovery
and DCR endpoints so MCP clients can onboard users through spec-aligned OAuth:

* `/.well-known/oauth-protected-resource`
* `/.well-known/oauth-authorization-server`
* `POST /register`
* `GET /authorize`
* `POST /token`
* callback route derived from `ATLASSIAN_OAUTH_REDIRECT_URI`

Use this for remote clients like ChatGPT/Codex that expect discovery + DCR.

<Warning>
  The DCR client's `redirect_uri` must be different from the OAuth proxy's own IdP
  callback. If a client tries to register the proxy callback as its redirect URI,
  registration is rejected with `invalid_redirect_uri` to prevent a callback loop.
</Warning>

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
   * `Authorization: Bearer <user_oauth_token>`
   * `X-Atlassian-Cloud-Id: <user_cloud_id>`

## Python Example

```python theme={null}
import asyncio
from mcp.client.streamable_http import streamablehttp_client
from mcp import ClientSession

user_token = "user-specific-oauth-token"
user_cloud_id = "user-specific-cloud-id"

async def main():
    async with streamablehttp_client(
        "http://localhost:9000/mcp",
        headers={
            "Authorization": f"Bearer {user_token}",
            "X-Atlassian-Cloud-Id": user_cloud_id
        }
    ) as (read_stream, write_stream, _):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            result = await session.call_tool(
                "jira_get_issue",
                {"issue_key": "PROJ-123"}
            )
            print(result)

asyncio.run(main())
```

<Note>
  * Requests without user-specific credentials are rejected unless `ALLOW_GLOBAL_CRED_FALLBACK=true`
  * User tokens are isolated per request - no cross-tenant data leakage
  * Falls back to global `ATLASSIAN_OAUTH_CLOUD_ID` if header not provided
</Note>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
