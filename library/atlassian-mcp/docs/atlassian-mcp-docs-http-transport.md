---
title: "HTTP Transport"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/http-transport.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use HTTP Transport."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport-2.md
---

# HTTP Transport

> Source: https://mcp-atlassian.soomiles.com/docs/http-transport.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HTTP Transport.

> Deploy MCP Atlassian as an HTTP service with SSE or streamable-http for multi-user and remote scenarios

Instead of using stdio, you can run the server as a persistent HTTP service. This enables multi-user scenarios and remote deployment.

## Transport Types

| Transport | Endpoint | Use Case |
| - | - | - |
| sse | /sse | Server-Sent Events, good for streaming |
| streamable-http | /mcp | HTTP-based, good for multi-user |

## Stateless Mode

For Kubernetes deployments or environments where session state should be ephemeral, use the --stateless flag with streamable-http transport:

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

> [!NOTE]
>
> The --stateless flag is only supported with streamable-http transport. Using it with stdio or sse will result in an error.

## Basic Setup

> [tab] SSE Transport
>
> ```bash theme={null}
> # Using uvx
> uvx mcp-atlassian --transport sse --port 9000 -vv
>
> # Or using Docker
> docker run --rm -p 9000:9000 \
>   --env-file /path/to/your/.env \
>   ghcr.io/sooperset/mcp-atlassian:latest \
>   --transport sse --port 9000 -vv
> ```
>
> IDE Configuration:
>
> ```json theme={null}
> {
>   "mcpServers": {
>     "mcp-atlassian-http": {
>       "url": "http://localhost:9000/sse"
>     }
>   }
> }
> ```

> [tab] Streamable-HTTP
>
> ```bash theme={null}
> # Using uvx
> uvx mcp-atlassian --transport streamable-http --port 9000 -vv
>
> # Or using Docker
> docker run --rm -p 9000:9000 \
>   --env-file /path/to/your/.env \
>   ghcr.io/sooperset/mcp-atlassian:latest \
>   --transport streamable-http --port 9000 -vv
> ```
>
> IDE Configuration:
>
> ```json theme={null}
> {
>   "mcpServers": {
>     "mcp-atlassian-service": {
>       "url": "http://localhost:9000/mcp"
>     }
>   }
> }
> ```

## TLS (HTTPS Listener)

By default the HTTP transports listen in plaintext, and TLS is typically terminated
by a reverse proxy or ingress in front of the server. For end-to-end TLS — for
example when policy requires encryption all the way to the pod — the server can
terminate TLS itself. Provide a certificate and private key (PEM) and the listener
switches to HTTPS:

```bash theme={null}
# Using flags
MCP_ATLASSIAN_USE_SYSTEM_TRUSTSTORE=false \
  uvx mcp-atlassian --transport streamable-http --port 9000 \
  --ssl-certfile /path/to/server-cert.pem \
  --ssl-keyfile /path/to/server-key.pem

# Or via environment variables (e.g. mounted from a Kubernetes Secret)
MCP_SSL_CERTFILE=/certs/tls.crt MCP_SSL_KEYFILE=/certs/tls.key \
  MCP_ATLASSIAN_USE_SYSTEM_TRUSTSTORE=false \
  uvx mcp-atlassian --transport streamable-http --port 9000
```

CLI flags override the environment variables, mirroring host/port precedence.

> [!WARNING]
>
> The HTTPS listener requires MCP_ATLASSIAN_USE_SYSTEM_TRUSTSTORE=false. The OS
> trust store injection (on by default) replaces Python's ssl.SSLContext with a
> client-side-only implementation that rejects every inbound TLS handshake, so
> startup aborts if both are enabled. Set it as a real environment variable or in
> the default .env file — --env-file is loaded too late to affect trust store
> injection.
>
> With the injection disabled, outbound SSL verification uses the bundled certifi
> CAs. If your Atlassian instance uses a private CA, point both
> REQUESTS_CA_BUNDLE (covers the Jira/Confluence REST clients and OAuth token
> exchange, via requests) and SSL_CERT_FILE (covers the OAuth proxy
> paths, via httpx) at your CA bundle; the bundle must also include public
> roots if you talk to Atlassian Cloud. Do not work around certificate errors
> with JIRA_SSL_VERIFY=false / CONFLUENCE_SSL_VERIFY=false — that disables
> verification on the channel carrying every user's credentials.
