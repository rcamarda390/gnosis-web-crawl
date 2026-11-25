---
title: "Schema Reference: alerting"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Schema Reference: alerting."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-5.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-7.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Schema Reference: alerting.

## alerting

Enterprise-only. Supports channels (array), rules (array), history_retention_days, evaluation_interval_seconds, and webhook_network.

Full documentation: [Alerting](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-alerting.md).

## access_profiles

Enterprise-only. Defines access profile templates that can later be attached to roles/users.

```json theme={null}
{
  "access_profiles": [
    {
      "name": "platform-default",
      "description": "Default platform profile",
      "is_active": true,
      "tags": ["platform", "default"],
      "provider_configs": [
        {
          "provider_name": "openai",
          "all_models_allowed": false,
          "allowed_models": ["gpt-4o", "gpt-4o-mini"]
        }
      ],
      "virtual_mcps": [
        { "virtual_mcp_name": "Platform Tools" }
      ],
      "mcp_configs": [
        { "mcp_client_id": "github", "tools_to_execute": ["create_pull_request", "list_issues"] }
      ]
    }
  ]
}
```

A profile grants MCP access through two keys:

| Field | Type | Description |
| - | - | - |
| virtual_mcps | array | Virtual MCPs the profile grants, as { "virtual_mcp_name": "<name>" }. The name is resolved on startup and one that matches no Virtual MCP is refused. An explicit empty array detaches every Virtual MCP from the profile. |
| mcp_configs | array | Per-client tool allowlists, as { "mcp_client_id": <id or name>, "tools_to_execute": [...] }. ["*"] means all of that client's tools including ones added later, [] means none, and a named list means only those tools. Client names are resolved to client ids at startup. |

> [!NOTE]
>
> virtual_mcp_id is accepted as an alternative to virtual_mcp_name and wins when both are set.
> Ids are assigned by the database, so prefer the name in a file that has to be portable across
> environments.

## access_profiles (cont. 1)

> [!NOTE]
>
> mcp_tool_groups, mcp_servers, and mcp_tool_overrides are the deprecated former spellings.
> They are still read and folded into virtual_mcps / mcp_configs at load time, with a warning in
> the startup logs. mcp_tool_groups is ignored when virtual_mcps is present; mcp_servers
> becomes a ["*"] allowlist for each listed client, except where mcp_configs already names that
> client. The new model has no exclude concept, so an mcp_tool_overrides entry with
> "action": "exclude" only narrows the tools Bifrost can enumerate for that client.
