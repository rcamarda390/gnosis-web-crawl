---
title: "Virtual MCPs: Configuration (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/virtual-mcps.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Virtual MCPs: Configuration (cont. 1)."
relates_to: ["bifrost-mcp-virtual-mcps", "bifrost-mcp-virtual-mcps-2", "bifrost-mcp-virtual-mcps-4"]
---

# Virtual MCPs

> Source: https://docs.getbifrost.ai/mcp/virtual-mcps.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Virtual MCPs: Configuration (cont. 1).

## Configuration (cont. 1)

    <Frame>
      <img src="https://mintcdn.com/bifrost/C4cl6jGxZkESS-hO/media/mcp/ui-virtual-mcp-wizard-access.png?fit=max&auto=format&n=C4cl6jGxZkESS-hO&q=85&s=79f5a6b51754a0834aa3efc6e514b547" alt="Virtual MCP wizard Access step assigning virtual keys" width="1738" height="1198" data-path="media/mcp/ui-virtual-mcp-wizard-access.png" />
    </Frame>

    5. **Review** - Confirm the endpoint URL, per-server tool summary, and staged keys, then **Create**.

    ### Edit, toggle, delete

    * Open a row to edit it in a sheet with **General / Tools / Access / Connect** tabs. The **Connect** tab shows the full endpoint URL and how to point a client at it. The slug field is read-only here (immutable after creation).
    * The table's **Enabled** switch toggles serving without opening the sheet.
    * **Delete** is confirmed via dialog and warns that the vMCP stops being served at `/mcp/<slug>` and is removed from any virtual keys it's assigned to.
  </Tab>

  <Tab title="API">
    Base path: `/api/mcp/virtual-mcps`. Requires governance to be enabled.

    **Create:**

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/mcp/virtual-mcps \
      -H "Content-Type: application/json" \
      -d '{
        "name": "Support Tools",
        "endpoint_slug": "support-tools",
        "description": "Ticketing + docs search",
        "enabled": true,
        "tools": [
          { "mcp_client_id": "zendesk", "tool_names": ["*"] },
          { "mcp_client_id": "docs-search", "tool_names": ["query", "get_page"] }
        ]
      }'
    ```

    **Response:**

## Configuration (cont. 2)

    ```json theme={null}
    {
      "virtual_mcp": {
        "id": 12,
        "name": "Support Tools",
        "endpoint_slug": "support-tools",
        "description": "Ticketing + docs search",
        "enabled": true,
        "tools": [
          { "mcp_client_id": "zendesk", "tool_names": ["*"] },
          { "mcp_client_id": "docs-search", "tool_names": ["query", "get_page"] }
        ],
        "virtual_key_ids": [],
        "created_at": "2026-09-04T10:00:00Z",
        "updated_at": "2026-09-04T10:00:00Z"
      }
    }
    ```

    **Other endpoints:**

    | Method | Path | Description |
    | - | - | - |
    | `GET` | `/api/mcp/virtual-mcps` | List (supports `search`, `limit`, `offset`) |
    | `GET` | `/api/mcp/virtual-mcps/{id}` | Get one |
    | `PUT` | `/api/mcp/virtual-mcps/{id}` | Update (`endpoint_slug` is ignored) |
    | `DELETE` | `/api/mcp/virtual-mcps/{id}` | Delete |
    | `POST` | `/api/mcp/virtual-mcps/{id}/virtual-keys/{vkId}` | Attach to a virtual key |
    | `DELETE` | `/api/mcp/virtual-mcps/{id}/virtual-keys/{vkId}` | Detach from a virtual key |

    **Request fields:**

    | Field | Type | Required | Description |
    | - | - | - | - |
    | `name` | string | Yes | Display name |
    | `endpoint_slug` | string | No | Honored on create only; derived from `name` when omitted; immutable after |
    | `description` | string | No | Free text |
    | `enabled` | boolean | No | Defaults to `true` |
    | `tools` | array | Yes | Tool specs: `mcp_client_id` + `tool_names` (`["*"]` = all current and future tools, `[]` = none) |

    <Note>
      Unknown `mcp_client_id`s are rejected on save. Unknown tool **names** are not validated on save; they're enforced at call time. A slug already used by another vMCP or a direct MCP client returns `409`.
    </Note>
  </Tab>

  <Tab title="config.json">
    Virtual MCPs are declared under `mcp.virtual_mcps`. They are reconciled into the config store at load and served at `/mcp/<endpoint_slug>`:
