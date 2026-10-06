---
title: "Tool Filtering: Configuration"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/filtering.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Tool Filtering: Configuration."
relates_to: ["bifrost-mcp-filtering", "bifrost-mcp-filtering-2", "bifrost-mcp-filtering-4"]
---

# Tool Filtering

> Source: https://docs.getbifrost.ai/mcp/filtering.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Tool Filtering: Configuration.

## Configuration

<Tabs>
  <Tab title="Web UI">
    1. Navigate to **Virtual Keys** in the governance section
    2. Create or edit a Virtual Key
    3. In **MCP Client Configurations**, add the clients and tools this VK can access

    <Frame>
      <img src="https://mintcdn.com/bifrost/WnuaQdIgfe5CCL4G/media/ui-virtual-key-mcp-filter.png?fit=max&auto=format&n=WnuaQdIgfe5CCL4G&q=85&s=c1d936fe29e77c103e50bc999cda8f65" alt="Virtual Key MCP Configuration" width="3492" height="2358" data-path="media/ui-virtual-key-mcp-filter.png" />
    </Frame>
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X POST http://localhost:8080/api/governance/virtual-keys \
      -H "Content-Type: application/json" \
      -d '{
        "name": "support-team-key",
        "mcp_configs": [
          {
            "mcp_client_name": "knowledge_base",
            "tools_to_execute": ["search", "get_article"]
          },
          {
            "mcp_client_name": "ticketing",
            "tools_to_execute": ["*"]
          }
        ]
      }'
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "governance": {
        "virtual_keys": [
          {
            "name": "support-team-key",
            "mcp_configs": [
              {
                "mcp_client_name": "knowledge_base",
                "tools_to_execute": ["search", "get_article"]
              },
              {
                "mcp_client_name": "ticketing",
                "tools_to_execute": ["*"]
              }
            ]
          }
        ]
      }
    }
    ```
  </Tab>
</Tabs>

## Virtual Key MCP Config Semantics

| Configuration | Result |
| - | - |
| `tools_to_execute: ["*"]` | All tools from this client |
| `tools_to_execute: []` | No tools from this client |
| `tools_to_execute: ["a", "b"]` | Only specified tools |
| Client not configured | All tools blocked from that client, unless the client is marked **Allow by Default** |

Learn more in [MCP Tool Filtering for Virtual Keys](../features/governance/mcp-tools).

***

## Filtering Logic

### How Filters Combine

1. **Client config** is the baseline (must include the tool)
2. **VK config** is the ceiling for the request (if the VK has MCP configs, or the client is marked Allow by Default)
3. **Request filters** narrow within that ceiling; an entry the VK does not allow is dropped

### Example Scenario

**Setup:**

* Client `filesystem` has `tools_to_execute: ["read_file", "write_file", "delete_file"]`
* Virtual Key `prod-key` has `mcp_configs: [{ mcp_client_name: "filesystem", tools_to_execute: ["read_file"] }]`

**Request with `prod-key`:**

```bash theme={null}
## filesystem-write_file is outside the key's allow-list
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Authorization: Bearer vk_prod_key" \
  -H "x-bf-mcp-include-tools: filesystem-write_file" \
  -d '...'
```

**Result:** No tools are attached. `write_file` is outside the key's allow-list, so the header prunes to nothing. Send `filesystem-read_file`, or omit the header, to get `read_file`.

**Request without VK (if allowed):**

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "x-bf-mcp-include-tools: filesystem-write_file" \
  -d '...'
```

**Result:** Only `write_file` is available (request header applies)

***
