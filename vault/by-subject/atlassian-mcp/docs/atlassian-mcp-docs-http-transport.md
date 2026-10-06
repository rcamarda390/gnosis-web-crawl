---
title: "HTTP Transport"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/http-transport.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use HTTP Transport."
relates_to: ["atlassian-mcp-docs-http-transport-2"]
---

# HTTP Transport

> Source: https://mcp-atlassian.soomiles.com/docs/http-transport.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use HTTP Transport.

> Deploy MCP Atlassian as an HTTP service with SSE or streamable-http for multi-user and remote scenarios

Instead of using `stdio`, you can run the server as a persistent HTTP service. This enables multi-user scenarios and remote deployment.

## Transport Types

| Transport | Endpoint | Use Case |
| - | - | - |
| `sse` | `/sse` | Server-Sent Events, good for streaming |
| `streamable-http` | `/mcp` | HTTP-based, good for multi-user |

## Stateless Mode

For Kubernetes deployments or environments where session state should be ephemeral, use the `--stateless` flag with streamable-http transport:

```bash theme={null}
# Using uvx
uvx mcp-atlassian --transport streamable-http --stateless --port 9000 -vv

# Or using Docker
docker run --rm -p 9000:9000 \
  --env-file /path/to/your/.env \
  ghcr.io/sooperset/mcp-atlassian:latest \
  --transport streamable-http --stateless --port 9000 -vv

# Or via environment variable
STATELESS=true uvx mcp-atlassian --transport streamable-http --port 9000
```

<Note>
  The `--stateless` flag is only supported with `streamable-http` transport. Using it with `stdio` or `sse` will result in an error.
</Note>

## Basic Setup

<Tabs>
  <Tab title="SSE Transport">
    ```bash theme={null}
    # Using uvx
    uvx mcp-atlassian --transport sse --port 9000 -vv

    # Or using Docker
    docker run --rm -p 9000:9000 \
      --env-file /path/to/your/.env \
      ghcr.io/sooperset/mcp-atlassian:latest \
      --transport sse --port 9000 -vv
    ```

    **IDE Configuration:**

    ```json theme={null}
    {
      "mcpServers": {
        "mcp-atlassian-http": {
          "url": "http://localhost:9000/sse"
        }
      }
    }
    ```
  </Tab>

  <Tab title="Streamable-HTTP">
    ```bash theme={null}
    # Using uvx
    uvx mcp-atlassian --transport streamable-http --port 9000 -vv

    # Or using Docker
    docker run --rm -p 9000:9000 \
      --env-file /path/to/your/.env \
      ghcr.io/sooperset/mcp-atlassian:latest \
      --transport streamable-http --port 9000 -vv
    ```

    **IDE Configuration:**

    ```json theme={null}
    {
      "mcpServers": {
        "mcp-atlassian-service": {
          "url": "http://localhost:9000/mcp"
        }
      }
    }
    ```
  </Tab>
</Tabs>

## Multi-User Authentication

Both transport types support per-request authentication where each user provides their own credentials.

## Authentication Methods

<Tabs>
  <Tab title="Cloud (OAuth)">
    ```json theme={null}
    {
      "mcpServers": {
        "mcp-atlassian-service": {
          "url": "http://localhost:9000/mcp",
          "headers": {
            "Authorization": "Bearer <USER_OAUTH_ACCESS_TOKEN>"
          }
        }
      }
    }
    ```
  </Tab>

  <Tab title="Server/DC (PAT)">
    Set a URL and a non-empty server-side PAT value for each enabled service:

    ```bash theme={null}
    JIRA_URL=https://jira.your-company.com
    JIRA_PERSONAL_TOKEN=unused

    CONFLUENCE_URL=https://confluence.your-company.com
    CONFLUENCE_PERSONAL_TOKEN=unused
    ```

    These values let the server build its URL, SSL, and proxy configuration at
    startup. The PAT sent with each request replaces the corresponding
    server-side value for that API call.

    ```json theme={null}
    {
      "mcpServers": {
        "mcp-atlassian-service": {
          "url": "http://localhost:9000/mcp",
          "headers": {
            "Authorization": "Token <USER_PERSONAL_ACCESS_TOKEN>"
          }
        }
      }
    }
    ```

    <Warning>
      Keep `ALLOW_GLOBAL_CRED_FALLBACK` disabled when using placeholder values.
      Requests without a PAT are rejected by default; enabling fallback would
      use the server-side value as a credential.
    </Warning>
  </Tab>
</Tabs>
