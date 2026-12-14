---
title: "OpenAPI Servers: Configuration (cont. 2)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/openapi-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAPI Servers: Configuration (cont. 2)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-openapi-servers-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-openapi-servers-5.md
---

# OpenAPI Servers

> Source: https://docs.getbifrost.ai/mcp/openapi-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAPI Servers: Configuration (cont. 2).

## Configuration (cont. 2)

> Replace the document on an existing server with PUT /api/mcp/client/{id}. The block is merged onto the stored one: every field you leave out keeps its stored value, including include_deprecated and max_response_bytes, and a redacted credential keeps the stored secret. An empty base_url removes the override, an empty spec_url removes the stored URL, and a security_credentials map replaces the stored set (schemes left out are removed). Renaming the server re-checks tools_to_execute, since long tool names are shortened to fit beside the name. Replace {id} with the server's ID, and pass the new document as a JSON-escaped string:
>
> ```bash theme={null}
> curl -X PUT "http://localhost:8080/api/mcp/client/{id}" \
>   -H "Content-Type: application/json" \
>   -H "Authorization: Bearer <admin-session-token>" \
>   -d '{
>     "openapi_config": { "spec": "<new document text>" },
>     "tools_to_execute": ["*"]
>   }'
> ```
>
> GET /api/mcp/client/{id}/openapi-spec returns the stored document; GET /api/mcp/clients leaves it out and reports spec_title, openapi_version, spec_size, spec_hash and operation_count instead.
>
> > [!NOTE]
> >
> > When dashboard authentication is disabled or unconfigured, spec_url and base_url must resolve to public addresses, the same rule that applies to an HTTP server's connection_string.

## Configuration (cont. 3)

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "petstore",
>         "connection_type": "openapi",
>         "auth_type": "headers",
>         "headers": { "X-Tenant": "acme" },
>         "tools_to_execute": ["getInventory", "getPetById"],
>         "openapi_config": {
>           "spec_file": "specs/petstore.yaml",
>           "base_url": "https://petstore3.swagger.io/api/v3",
>           "security_credentials": {
>             "api_key": { "value": "env.PETSTORE_API_KEY" }
>           },
>           "include_deprecated": false
>         }
>       }
>     ]
>   }
> }
> ```
>
> openapi_config needs at least one document source, used in this order of precedence: spec (inline text), spec_file (a path relative to the config directory, read at load), then spec_url (fetched at every connect when neither of the others is set). Next to spec, spec_url records where the document came from and resolves its relative servers, so keep it when the document uses them. Editing the document, base URL or credentials in config.json is picked up on the next restart like any other client change.

## Configuration (cont. 4)

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   mcp:
>     enabled: true
>     clientConfigs:
>       - name: "petstore"
>         connectionType: "openapi"
>         authType: "headers"
>         headers:
>           X-Tenant: "acme"
>         toolsToExecute: ["getInventory", "getPetById"]
>         openapiConfig:
>           specUrl: "https://petstore3.swagger.io/api/v3/openapi.json"
>           baseUrl: "https://petstore3.swagger.io/api/v3"
>           securityCredentials:
>             api_key:
>               value: "env.PETSTORE_API_KEY"
>           includeDeprecated: false
> ```
>
> openapiConfig renders into openapi_config, and takes the same document sources: spec, specFile or specUrl. specFile is read relative to bifrost.appDir, so mount the document into the pod with volumes and volumeMounts; specUrl or an inline spec needs no mount. Supply env. references through extraEnv or bifrost.providerSecrets.

## Go SDK

The parser lives in framework/openapimcp; core only knows the hook. Register the factory once and declare clients with connection_type: "openapi":

```go theme={null}
import "github.com/maximhq/bifrost/framework/openapimcp"

cfg.MCPConfig.InProcessServerFactory = openapimcp.Factory(openapimcp.WithConfigDir("/etc/bifrost"))
```

Without a factory, an openapi client fails to connect with an error naming the missing hook.
