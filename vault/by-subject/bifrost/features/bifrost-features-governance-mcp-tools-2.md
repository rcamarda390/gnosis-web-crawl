---
title: "MCP Tool Filtering: Setting MCP Tool Restrictions"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/mcp-tools.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use MCP Tool Filtering: Setting MCP Tool Restrictions."
relates_to: ["bifrost-features-governance-mcp-tools", "bifrost-features-governance-mcp-tools-3"]
---

# MCP Tool Filtering

> Source: https://docs.getbifrost.ai/features/governance/mcp-tools.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use MCP Tool Filtering: Setting MCP Tool Restrictions.

## Setting MCP Tool Restrictions

<Tabs group="mcp-tool-restrictions">
  <Tab title="Web UI">
    You can configure which tools a Virtual Key has access to via the UI.

    1. Go to **Virtual Keys** page.
    2. Create/Edit virtual key
           <img src="https://mintcdn.com/bifrost/WnuaQdIgfe5CCL4G/media/ui-virtual-key-mcp-filter.png?fit=max&auto=format&n=WnuaQdIgfe5CCL4G&q=85&s=c1d936fe29e77c103e50bc999cda8f65" alt="Virtual Key MCP Tool Restrictions" width="3492" height="2358" data-path="media/ui-virtual-key-mcp-filter.png" />
    3. In **MCP Client Configurations** section, add the MCP client you want to restrict the VK to
    4. Select the specific tools to allow, or choose **Allow All Tools** to permit all current and future tools from that client (stored as `*`). Leaving the list empty blocks all tools for that client.
    5. Click on the **Save** button
  </Tab>

  <Tab title="API">
    You can configure this via the REST API when creating (`POST`) or updating (`PUT`) a virtual key.

    **Create Virtual Key:**

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/governance/virtual-keys \
      -H "Content-Type: application/json" \
      -d '{
        "name": "vk-for-billing-support",
        "mcp_configs": [
          {
            "mcp_client_name": "billing-client",
            "tools_to_execute": ["check-status"]
          },
          {
            "mcp_client_name": "support-client",
            "tools_to_execute": ["*"]
          }
        ]
      }'
    ```

    **Update Virtual Key:**

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id} \
      -H "Content-Type: application/json" \
      -d '{
        "mcp_configs": [
          {
            "mcp_client_name": "billing-client",
            "tools_to_execute": ["check-status"]
          },
          {
            "mcp_client_name": "support-client",
            "tools_to_execute": ["*"]
          }
        ]
      }'
    ```

    **Behavior:**

## Setting MCP Tool Restrictions (cont. 1)

    * The virtual key can only access the `check-status` tool from `billing-client`.
    * It can access all tools from `support-client`.
    * Any other MCP client is implicitly blocked for this key, unless it is marked **Allow by Default**, in which case all of its tools are reachable too, since neither `billing-client` nor `support-client` configures it.
  </Tab>

  <Tab title="config.json">
    You can also define MCP tool restrictions directly in your `config.json` file. The `mcp_configs` array under a virtual key should reference the MCP client by name.

    ```json theme={null}
    {
      "governance": {
        "virtual_keys": [
          {
            "id": "vk-billing-support-only",
            "name": "VK for Billing and Support",
            "mcp_configs": [
              {
                "mcp_client_name": "billing-client",
                "tools_to_execute": ["check-status"]
              },
              {
                "mcp_client_name": "support-client",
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
