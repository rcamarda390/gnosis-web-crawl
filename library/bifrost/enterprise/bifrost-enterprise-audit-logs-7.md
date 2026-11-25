---
title: "Audit Logs: Users, roles and access profiles (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Audit Logs: Users, roles and access profiles (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-6.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-8.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Audit Logs: Users, roles and access profiles (cont. 1).

## Users, roles and access profiles (cont. 1)

| Event | What it means and when it occurs |
| - | - |
| access_profile.role_detached | An access profile is unlinked from a role. |
| access_profile.propagation_started | An admin starts pushing access profile changes out to the users who have it. |
| access_profile.propagated | Propagation finishes. Also written as a system event when the propagation job ends. |
| access_profile.vk_rotated | System event. Scheduled rotation of the virtual keys an access profile manages runs. The outcome is failure if any key failed to rotate. |

## Identity providers and directory sync

| Event | What it means and when it occurs |
| - | - |
| identity_provider.created | An SSO identity provider is configured. Severity high. |
| identity_provider.updated | An identity provider's settings change. Severity high. |
| identity_provider.deleted | An identity provider is removed. Severity high. |
| scim.provisioning_token_rotated | The SCIM provisioning token is replaced. Severity high. |
| directory.sync_started | An admin starts a directory sync of users, teams or business units. |
| directory.import_started | An admin starts importing users from the identity provider. |
| directory.reconcile_started | An admin starts an identity reconcile against the identity provider. |
| directory.synced | System event. A directory sync, import or SCIM group membership job finishes. |
| identity.reconciled | System event. An identity reconcile job finishes. |
| scim.user_created | System event. The identity provider creates a user over SCIM. |
| scim.user_updated | System event. The identity provider updates a user over SCIM. |
| scim.user_deactivated | System event. The identity provider marks a user inactive over SCIM. |
| scim.user_deleted | System event. The identity provider deletes a user over SCIM. |
| scim.group_created | System event. The identity provider creates a group over SCIM. |
| scim.group_updated | System event. The identity provider renames a group or changes its members over SCIM. |
| scim.group_deleted | System event. The identity provider deletes a group over SCIM. |

## MCP

| Event | What it means and when it occurs |
| - | - |
| mcp_client.created | An MCP server connection is added. |
| mcp_client.updated | An MCP server connection's settings change. |
| mcp_client.deleted | An MCP server connection is removed. |
| mcp_client.reconnected | An admin reconnects an MCP server. |
| mcp_client.tools_refreshed | The tool list of an MCP server is fetched again. |
| mcp_client.oauth_completed | The OAuth flow for an MCP server finishes and the connection is authorized. |
| mcp_client.reauthorization_started | An admin starts a new OAuth authorization for an MCP server. |
| mcp_client.reregistered | Bifrost registers itself again as an OAuth client with an MCP server before reauthorizing. |
| mcp_client.verification_initiated | An admin starts verifying a new MCP server's OAuth setup. |
| mcp_client.headers_verified | Custom headers for an MCP server are checked against the server. |
| mcp_client.exchange_verified | A token exchange setup for an MCP server is checked against the server. |
| mcp_tool_group.created | An MCP tool group is created. |
| mcp_tool_group.updated | An MCP tool group's tools or settings change. |
| mcp_tool_group.deleted | An MCP tool group is deleted. |
| virtual_mcp.created | A virtual MCP server is created. |
| virtual_mcp.updated | A virtual MCP server's tools or settings change. |
| virtual_mcp.deleted | A virtual MCP server is deleted. |
| virtual_mcp.virtual_key_attached | A virtual key is given access to a virtual MCP server. |
| virtual_mcp.virtual_key_detached | A virtual key's access to a virtual MCP server is removed. |
| mcp_library_entry.created | An entry is added to the MCP server library. |
| mcp_library_entry.deleted | An entry is removed from the MCP server library. |
| mcp_library.synced | An admin forces an immediate sync of the MCP server library catalog. |
| mcp_session.revoked | A user's MCP OAuth session is revoked. |
