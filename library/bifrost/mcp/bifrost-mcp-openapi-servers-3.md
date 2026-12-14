---
title: "OpenAPI Servers: Configuration"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/openapi-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAPI Servers: Configuration."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-openapi-servers-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-openapi-servers-4.md
---

# OpenAPI Servers

> Source: https://docs.getbifrost.ai/mcp/openapi-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAPI Servers: Configuration.

## Configuration

> [tab] Web UI
>
> 1. Navigate to MCP Gateway and click Add MCP Server.
> 2. Under Server source, choose Generate from an OpenAPI spec (marked BETA). The connection type and connection URL fields give way to the document source.
> 3. Supply the document: Paste it or Upload a file and it is parsed as soon as you stop typing, or give its URL and click Fetch spec. Parse errors show under the editor, with Parse again to retry.
>
> OpenAPI document source in the New MCP Server sheet
>
> 4. Review the preview: the document's title and version, the Base URL, credential inputs for its security schemes, and the operations. Untick anything the server should not expose. Unsupported operations are shown disabled with the reason.
>
> Parsed operations, base URL and credentials
>
> 5. Set the server's name, auth type, static headers and the other options as for any server, then click Create.
>
> To swap the document later, open the server's actions menu and click Edit, then on the General tab click Replace spec. Each operation is matched by method and path, so a selected operation stays selected, and its auto-execute setting and tool price follow it, even if its tool name changes. Settings of operations the new document drops are removed. The server is rebuilt from the new document when you save.
>
> Stored document summary and Replace spec on the edit sheet

## Configuration (cont. 1)

> [tab] API
>
> Preview first to see the tool names the document yields:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/openapi/preview \
>   -H "Content-Type: application/json" \
>   -H "Authorization: Bearer <admin-session-token>" \
>   -d '{
>     "spec_url": "https://petstore3.swagger.io/api/v3/openapi.json"
>   }'
> ```
>
> The response lists tools (name, method, path, input schema), unsupported operations with a reason, security_schemes, servers, the resolved base_url, and echoes the fetched document as spec together with spec_url, the URL it was finally read from after redirects. Send that URL with the document on create, so relative servers resolve the way the preview showed them. Then create the server, naming the tools to expose:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client \
>   -H "Content-Type: application/json" \
>   -H "Authorization: Bearer <admin-session-token>" \
>   -d '{
>     "name": "petstore",
>     "connection_type": "openapi",
>     "auth_type": "none",
>     "tools_to_execute": ["getInventory", "getPetById"],
>     "openapi_config": {
>       "spec_url": "https://petstore3.swagger.io/api/v3/openapi.json",
>       "base_url": "https://petstore3.swagger.io/api/v3",
>       "security_credentials": {
>         "api_key": { "value": "env.PETSTORE_API_KEY" }
>       }
>     }
>   }'
> ```
>
> The env.PETSTORE_API_KEY reference needs an authenticated admin session: when dashboard authentication is disabled or unconfigured, env. and vault. references in security_credentials are refused with 403 (literal values are accepted). spec (inline text) can be sent instead of spec_url. A spec_url is fetched once and stored with the server. Unknown names in tools_to_execute are rejected with 400, as are auth_type values other than none, headers, per_user_headers and aws_sigv4.
>
