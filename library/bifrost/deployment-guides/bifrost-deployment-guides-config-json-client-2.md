---
title: "Client Configuration: Request & Response Logging (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/client.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Client Configuration: Request & Response Logging (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-3.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/client.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Client Configuration: Request & Response Logging (cont. 1).

## Request & Response Logging (cont. 1)

Set disable_content_logging: true for HIPAA / PCI compliance workloads where message content must not be persisted, and keep retain_content_in_object_storage: false: with it on, the full payload of every content-disabled request is still persisted in the object storage bucket. A virtual key or project with its own disable_content_logging: false overrides this for its traffic, so audit your keys and projects as well.

> [!WARNING]
>
> This setting does not apply to observability connectors. Each connector (BigQuery, Kafka, Pub/Sub, OpenTelemetry, Datadog) has its own disable_content_logging flag that defaults to false and is read independently of this one. Setting the client flag alone still exports full message content to every configured connector.
>
> For a compliance workload where content must not leave the deployment, set disable_content_logging: true on every configured connector as well. These flags do not cover every exported value: BigQuery writes params and tools regardless of its flag, and captured request headers are exported regardless of content flags. If those fields or headers can contain sensitive data, do not export them or apply separate controls. Keep allow_per_request_content_storage_override off, and make sure no virtual key or project sets disable_content_logging: false. If retain_content_in_object_storage is on, its bucket holds the full payload of every content-disabled request: turn it off when content must not be persisted, or keep the bucket inside the approved deployment boundary when retention is allowed but content must not leave the deployment. See [Content Logging](https://docs.getbifrost.ai/features/observability/content-logging.md) for how the layers compose, and for retain_content_in_object_storage, which keeps content in your storage bucket while hiding it from the UI and API.

## Request & Response Logging (cont. 2)

```json theme={null}
{
  "client": {
    "enable_logging": true,
    "disable_content_logging": true,
    "log_retention_days": 90,
    "logging_headers": ["x-request-id", "x-user-id"]
  }
}
```

## Reverse Proxy

When Bifrost acts as an OAuth client to upstream MCP servers, the redirect_uri it registers is built from the incoming Host header by default - behind a reverse proxy that is the proxy's internal address, not its public one. One setting lets you override it with the proxy's public URL.

| Field | Type | Default | Description |
| - | - | - | - |
| mcp_external_client_url | string or EnvVar | - | Public base URL Bifrost uses as the redirect_uri against upstream MCP servers |
| mcp_client_metadata_url | string or EnvVar | - | Full HTTPS URL where you host Bifrost's client metadata document, when upstream MCP servers cannot reach Bifrost. See [hosting the document yourself](https://docs.getbifrost.ai/mcp/auth/oauth.md#hosting-the-document-yourself) |

This field supports env var syntax ("env.MY_VAR"). When unset, it falls back to the incoming Host header.

### The client role

When Bifrost connects to an upstream MCP server (Notion, Jira, GitHub, etc.) on behalf of a user, it acts as an OAuth *client*. mcp_external_client_url is the callback Bifrost registers as its redirect_uri with those upstream providers - they redirect the user's browser to <client URL>/api/oauth/callback after login. Set it to the proxy's public URL so the callback resolves to a publicly reachable address.

### Example

```json theme={null}
{
  "client": {
    "mcp_external_client_url": "env.BIFROST_EXTERNAL_URL"
  }
}
```

Or as a plain URL:

```json theme={null}
{
  "client": {
    "mcp_external_client_url": "https://oauth.yourcompany.com"
  }
}
```

When left empty, the redirect_uri falls back to the request's Host header - correct for development or when no reverse proxy fronts Bifrost.

This setting is also configurable via the UI (MCP Gateway → MCP Settings) and the management API, with no restart required.
