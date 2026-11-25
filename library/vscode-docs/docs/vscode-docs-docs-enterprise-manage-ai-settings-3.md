---
title: "Manage AI settings in enterprise environments: Use Copilot enterprise-managed settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage AI settings in enterprise environments: Use Copilot enterprise-managed settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-4.md
---

# Manage AI settings in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage AI settings in enterprise environments: Use Copilot enterprise-managed settings.

## Use Copilot enterprise-managed settings

Configure and administer enterprise-managed settings by following the GitHub documentation:

* [Get started with enterprise-managed settings](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/get-started) explains delivery, configuration files, team overrides, validation, and troubleshooting.
* [Enterprise-managed settings reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings) lists supported keys, values, combination behavior, and client coverage.

Not every enterprise-managed setting applies to every client. Before you configure a setting for VS Code, check the Supported clients column in the [enterprise-managed settings reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#supported-keys).

## Configure managed MCP server access

Use allowedMcpServers in Copilot enterprise-managed settings to limit which [MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) developers can install and run. Use deniedMcpServers to block servers even when they match the allowlist. Configure these keys through a [supported managed-settings delivery method](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/get-started), not in a developer's editor settings or mcp.json.

For example, the following managed settings permit remote servers under https://mcp.example.com/, except the blocked endpoint:

```json
{
    "allowedMcpServers": [
        {
            "serverUrl": "https://mcp.example.com/*"
        }
    ],
    "deniedMcpServers": [
        {
            "serverUrl": "https://mcp.example.com/blocked"
        }
    ]
}
```

Each rule uses one matcher:

* serverUrl matches a remote server's URL and supports * wildcards.
* serverCommand matches a local server's exact command followed by its arguments, in order.
* serverName matches the configured server name. The configuration author supplies this name, so it does not verify the command, endpoint, or publisher.

Prefer command or URL rules when you need to constrain what runs or where it connects. If the allowlist contains command rules, local servers must match a command rule rather than a name rule. If it contains URL rules, remote servers must match a URL rule.

#### Managed allowlists and registry precedence

An MCP registry is a catalog for discovering and installing servers. A managed allowlist determines which servers your organization permits. Starting with VS Code 1.145, an enterprise-managed allowlist takes precedence over registry-only access for editor-managed MCP servers:

## Configure managed MCP server access (cont. 1)

| Server configuration | Result |
|----------------------|--------|
| Matches the managed allowlist but is absent from the registry. | Permitted, unless a deny rule or MCP disablement blocks it. |
| Appears in the registry but does not match the managed allowlist. | Blocked. Registry membership does not grant an exception. |

The registry remains available for discovery. These precedence rules apply to editor-managed servers, including Local harness feature(local-harness) sessions, not servers owned by an [Agent Host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md).

* An explicit allowedMcpServers: [] blocks all servers. It does not fall back to registry approval.
* Removing allowedMcpServers restores the effective access mode, including registry-only access, and any deny rules.
* Deny rules and explicit MCP disablement, such as setting(chat.mcp.access) set to "none", still take priority over the allowlist.

User settings and workspace server definitions cannot broaden the enterprise-managed allowlist or remove its deny rules. Commands and URLs are checked again after variable resolution. Configuration edits must still match the managed rules, even if the server keeps its registry name.

See Verify applied managed settings to inspect the effective configuration and its source.
