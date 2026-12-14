---
title: "Schema Reference: client (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Schema Reference: client (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-5.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Schema Reference: client (cont. 2).

## client (cont. 2)

| Field | Type | Default | Description |
| - | - | - | - |
| mcp_disable_auto_tool_inject | boolean | false | Disable automatic MCP tool injection |
| mcp_openapi_max_spec_mb | integer | 0 | Size limit in MiB on an OpenAPI MCP server's spec (0 = default of 32, maximum 256). A pasted or uploaded spec is sent inside a JSON request body, so it is also capped by max_request_body_size_mb: to accept a larger one, set that above the spec size with headroom for JSON escaping, and restart the server, since the body limit is read at startup. A request that sends only spec_url is not subject to that cap, since the server fetches the document itself; the dashboard, however, saves a URL import as the inline document its preview fetched, so a URL import larger than max_request_body_size_mb fails there |
| bifrost_url | string or secret reference | - | The gateway's public base URL (scheme, host and base path) as clients reach it through your proxy. Required for the [Bifrost MCP server](by-subject/bifrost/features/bifrost-features-bifrost-mcp-server.md) at /v1/mcp: its tool calls arrive as if through it, so the URLs their routes build use it. Unset disables it; the Host the client sent is never used instead |
| bifrost_mcp_allow_writes | boolean | true | Whether /v1/mcp serves the non-GET /api operations as tools. Routes outside /api (inference, batch, files) are served either way, and every call is authorized by the caller's own credential |
| async_job_result_ttl | integer | 3600 | TTL for async job results in seconds |
| disable_db_pings_in_health | boolean | false | Exclude DB connectivity from /health |
| routing_chain_max_depth | integer | 10 | Max routing rule chain evaluation depth |
| mcp_external_client_url | string \| EnvVar | - | Public base URL used as redirect_uri against upstream MCP OAuth providers; supports "env.MY_VAR" |

## client (cont. 3)

| Field | Type | Default | Description |
| - | - | - | - |
| mcp_client_metadata_url | string \| EnvVar | - | Full HTTPS URL where you host Bifrost's client metadata document for upstream MCP servers that cannot reach Bifrost; when unset, Bifrost serves it itself. Supports "env.MY_VAR" |
| mcp_oauth_client_name | string | Bifrost MCP Gateway | Name upstream MCP servers show for Bifrost on their consent screens; at most 255 bytes |
| mcp_oauth_client_uri | string | - | HTTPS URL of the website shown with that name; when unset, Bifrost's own public URL is used |
| mcp_oauth_logo_uri | string | - | HTTPS URL of the logo shown with that name; when unset, no logo is sent |
| a2a_private_allowlist | array of strings | [] | Private hosts, IPs, or CIDRs permitted for Agent Gateway card, OAuth, and runtime connections; link-local and metadata addresses stay blocked |
| a2a_external_client_url | string or secret reference | - | Public base URL required for Agent Gateway protocol operations; management remains available when unset |
| skills_external_client_url | string or secret reference | - | Public base URL required for skills marketplace registration and serving; skill management and downloads remain available when unset |

Full documentation: [Client Configuration](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md).
