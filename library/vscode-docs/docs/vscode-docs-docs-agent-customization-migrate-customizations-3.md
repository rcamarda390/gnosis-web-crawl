---
title: "Migrate customizations to the Copilot harness in VS Code: Migrate MCP servers"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Migrate MCP servers."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-4.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Migrate MCP servers.

## Migrate MCP servers

MCP server migration moves compatible configurations to files that the Copilot harness reads directly:

Migration is different from [editor forwarding](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md), which can make eligible existing definitions available without moving their configuration. Neither path preserves every editor-specific capability. Check [MCP support and limitations](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md) if your workflow depends on prompts, resources, sampling, or interactive UI.

| Existing configuration | Destination |
|------------------------|-------------|
| Workspace .vscode/mcp.json | .mcp.json at the corresponding workspace root |
| VS Code profile mcp.json | $COPILOT_HOME/mcp-config.json, or ~/.copilot/mcp-config.json when COPILOT_HOME is not set |

The automatic migration writes workspace servers to .mcp.json at the workspace root. Commit the file to source control when your team should share the configuration. For a remote or Dev Container session, paths and user configuration belong to the machine or container where the agent runs.

To migrate MCP servers:

1. Expand the MCP Servers group for the workspace or your profile.
1. Select the servers you want to migrate.
1. Review the source, destination, and any properties that the destination format cannot preserve.
1. Select Migrate for the group. You can also open one server and select Migrate from its detail page.
1. Open the destination file and test the server with the Copilot harness.

Test authentication and the capabilities your workflow needs, not only whether the server starts. Editor sampling model permissions, development mode, and editor-provided UI are not portable configuration properties.

VS Code writes and verifies each destination entry before removing the migrated entry from its source file. Unselected servers and servers that cannot be migrated stay in their current files.

## Migrate MCP servers (cont. 1)

A migration with changes can remove VS Code-specific metadata, including registry update information, version metadata, development-mode behavior, or per-server sandbox settings. The migration page lists the changes for each server.

> [!IMPORTANT]
> Disabled state is not stored in .mcp.json or mcp-config.json. VS Code preserves workspace disablement in the current profile when possible, but user-level disablement can be lost. Other Copilot clients and other machines can treat the migrated server as enabled. Review the server's enabled state in each client before use.

Servers that cannot migrate automatically appear under Needs manual review. Select Review to open the server details and the source configuration. Resolve configuration errors, missing values, or duplicate server names, and then retry. You can also use Migrate with Agent for guided help. For MCP formats and supported locations, see the [MCP configuration reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).
