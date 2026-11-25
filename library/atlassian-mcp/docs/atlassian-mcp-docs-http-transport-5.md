---
title: "HTTP Transport: Python Example"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/http-transport.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use HTTP Transport: Python Example."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport-4.md
---

# HTTP Transport

> Source: https://mcp-atlassian.soomiles.com/docs/http-transport.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HTTP Transport: Python Example.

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

> [!NOTE]
>
> * Requests without user-specific credentials are rejected unless ALLOW_GLOBAL_CRED_FALLBACK=true
> * User tokens are isolated per request - no cross-tenant data leakage
> * Falls back to global ATLASSIAN_OAUTH_CLOUD_ID if header not provided
