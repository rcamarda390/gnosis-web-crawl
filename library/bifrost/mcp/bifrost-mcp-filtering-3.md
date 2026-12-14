---
title: "Tool Filtering: Configuration"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/filtering.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Tool Filtering: Configuration."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-filtering.md
  - by-subject/bifrost/mcp/bifrost-mcp-filtering-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-filtering-4.md
---

# Tool Filtering

> Source: https://docs.getbifrost.ai/mcp/filtering.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Tool Filtering: Configuration.

## Configuration

> [tab] Web UI
>
> 1. Navigate to Virtual Keys in the governance section
> 2. Create or edit a Virtual Key
> 3. In MCP Client Configurations, add the clients and tools this VK can access
>
> Virtual Key MCP Configuration

> [tab] API
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/governance/virtual-keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "support-team-key",
>     "mcp_configs": [
>       {
>         "mcp_client_name": "knowledge_base",
>         "tools_to_execute": ["search", "get_article"]
>       },
>       {
>         "mcp_client_name": "ticketing",
>         "tools_to_execute": ["*"]
>       }
>     ]
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "governance": {
>     "virtual_keys": [
>       {
>         "name": "support-team-key",
>         "mcp_configs": [
>           {
>             "mcp_client_name": "knowledge_base",
>             "tools_to_execute": ["search", "get_article"]
>           },
>           {
>             "mcp_client_name": "ticketing",
>             "tools_to_execute": ["*"]
>           }
>         ]
>       }
>     ]
>   }
> }
> ```

## Virtual Key MCP Config Semantics

| Configuration | Result |
| - | - |
| tools_to_execute: ["*"] | All tools from this client |
| tools_to_execute: [] | No tools from this client |
| tools_to_execute: ["a", "b"] | Only specified tools |
| Client not configured | All tools blocked from that client, unless the client is marked Allow by Default |

Learn more in [MCP Tool Filtering for Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-mcp-tools.md).

## Filtering Logic

### How Filters Combine

1. Client config is the baseline (must include the tool)
2. VK config is the ceiling for the request (if the VK has MCP configs, or the client is marked Allow by Default)
3. Request filters narrow within that ceiling; an entry the VK does not allow is dropped

### Example Scenario

Setup:

* Client filesystem has tools_to_execute: ["read_file", "write_file", "delete_file"]
* Virtual Key prod-key has mcp_configs: [{ mcp_client_name: "filesystem", tools_to_execute: ["read_file"] }]

Request with prod-key:

```bash theme={null}
## filesystem-write_file is outside the key's allow-list
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Authorization: Bearer vk_prod_key" \
  -H "x-bf-mcp-include-tools: filesystem-write_file" \
  -d '...'
```

Result: No tools are attached. write_file is outside the key's allow-list, so the header prunes to nothing. Send filesystem-read_file, or omit the header, to get read_file.

Request without VK (if allowed):

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "x-bf-mcp-include-tools: filesystem-write_file" \
  -d '...'
```

Result: Only write_file is available (request header applies)

## Common Patterns

### Read-Only Access

Allow only read operations:

```json theme={null}
{
  "tools_to_execute": ["read_file", "list_directory", "get_file_info"]
}
```

### Environment-Based Filtering

Use different VKs for different environments:

```json theme={null}
{
  "virtual_keys": [
    {
      "name": "development",
      "mcp_configs": [
        { "mcp_client_name": "filesystem", "tools_to_execute": ["*"] },
        { "mcp_client_name": "database", "tools_to_execute": ["*"] }
      ]
    },
    {
      "name": "production",
      "mcp_configs": [
        { "mcp_client_name": "filesystem", "tools_to_execute": ["read_file"] },
        { "mcp_client_name": "database", "tools_to_execute": ["query"] }
      ]
    }
  ]
}
```

### Per-User Tool Access

Create VKs for different user roles:

```json theme={null}
{
  "virtual_keys": [
    {
      "name": "viewer-role",
      "mcp_configs": [
        { "mcp_client_name": "documents", "tools_to_execute": ["view", "search"] }
      ]
    },
    {
      "name": "editor-role",
      "mcp_configs": [
        { "mcp_client_name": "documents", "tools_to_execute": ["view", "search", "edit", "create"] }
      ]
    },
    {
      "name": "admin-role",
      "mcp_configs": [
        { "mcp_client_name": "documents", "tools_to_execute": ["*"] }
      ]
    }
  ]
}
```
