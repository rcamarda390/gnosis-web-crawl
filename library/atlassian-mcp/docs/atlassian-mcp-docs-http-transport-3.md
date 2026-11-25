---
title: "HTTP Transport: Docker"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/http-transport.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use HTTP Transport: Docker."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport-2.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport-4.md
---

# HTTP Transport

> Source: https://mcp-atlassian.soomiles.com/docs/http-transport.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HTTP Transport: Docker.

## Docker

The official image works from /app. To upload files from the host, mount a dedicated
directory and point the variable at it:

```bash theme={null}
docker run --rm -p 9000:9000 \
  --env-file /path/to/your/.env \
  -e MCP_ATLASSIAN_FILES_DIR=/data/files \
  -v /srv/mcp-atlassian/files:/data/files \
  ghcr.io/sooperset/mcp-atlassian:latest \
  --transport streamable-http --port 9000
```

## Multi-User Authentication

Both transport types support per-request authentication where each user provides their own credentials.

## Authentication Methods

> [tab] Cloud (OAuth)
>
> ```json theme={null}
> {
>   "mcpServers": {
>     "mcp-atlassian-service": {
>       "url": "http://localhost:9000/mcp",
>       "headers": {
>         "Authorization": "Bearer <USER_OAUTH_ACCESS_TOKEN>"
>       }
>     }
>   }
> }
> ```

> [tab] Server/DC (PAT)
>
> Set a URL and a non-empty server-side PAT value for each enabled service:
>
> ```bash theme={null}
> JIRA_URL=https://jira.your-company.com
> JIRA_PERSONAL_TOKEN=unused
>
> CONFLUENCE_URL=https://confluence.your-company.com
> CONFLUENCE_PERSONAL_TOKEN=unused
> ```
>
> These values let the server build its URL, SSL, and proxy configuration at
> startup. The PAT sent with each request replaces the corresponding
> server-side value for that API call.
>
> ```json theme={null}
> {
>   "mcpServers": {
>     "mcp-atlassian-service": {
>       "url": "http://localhost:9000/mcp",
>       "headers": {
>         "Authorization": "Token <USER_PERSONAL_ACCESS_TOKEN>"
>       }
>     }
>   }
> }
> ```
>
> > [!WARNING]
> >
> > Keep ALLOW_GLOBAL_CRED_FALLBACK disabled when using placeholder values.
> > Requests without a PAT are rejected by default; enabling fallback would
> > use the server-side value as a credential.

## Restrict Request-Supplied URLs

Over HTTP, clients can name their own instance with the
X-Atlassian-Jira-Url / X-Atlassian-Confluence-Url headers (header-based PAT).
Set MCP_ALLOWED_URL_DOMAINS to the domains your users connect to:

```bash theme={null}
MCP_ALLOWED_URL_DOMAINS=atlassian.net,jira.example.com
```

Without it, any public host is accepted and the server logs a warning at
startup. The allowlist will be required for HTTP transports with header-based
URLs in v0.25.

Worker threads for upstream calls come from three kinds of pools:

| Sites | Threads | Time limit |
| - | - | - |
| JIRA_URL, CONFLUENCE_URL, and with Cloud OAuth the api.atlassian.com paths of ATLASSIAN_OAUTH_CLOUD_ID | JIRA_FETCHER_MAX_WORKERS (default 8) per site, not shared | None |
| MCP_ALLOWED_URL_DOMAINS hosts and Atlassian Cloud | 32 shared, at most 16 per site | None |
| Other request-supplied hosts | 8 shared | 120 seconds per call |

The 120 seconds include the time a call waits for a free thread, and the call
stops at that limit even when the upstream closes the connection after its
response. Add your users' self-hosted domains to the allowlist so their calls
use the larger pool without that time limit.

Address checks of request-supplied URLs have 8 threads of their own (4 for
allowlisted and Atlassian Cloud hosts, 4 for other hosts). DNS lookups made
during a call have 8 more. Only calls with the 120-second limit (calls to
hosts named only in a request header) use those 8; every other call looks up
its address in its own thread, whatever host it connects to. In total the server runs at most 56 threads for calls,
checks and lookups (32 + 8 + 8 + 8), plus JIRA_FETCHER_MAX_WORKERS for each
site in the first row of the table.
