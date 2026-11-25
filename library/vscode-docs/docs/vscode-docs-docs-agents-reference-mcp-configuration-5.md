---
title: "MCP configuration reference: Editor forwarding to Copilot"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use MCP configuration reference: Editor forwarding to Copilot."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-6.md
---

# MCP configuration reference

> Source: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP configuration reference: Editor forwarding to Copilot.

## Editor forwarding to Copilot

Editor forwarding reuses an eligible server definition in a Copilot session. It does not move the original file or turn an editor-managed server connection into the runtime's connection. Prefer native configuration for integrations that must work without the editor.

* Workspace .vscode/mcp.json, profile configurations, and eligible extension-provided definitions can be forwarded. Extension discovery and definition resolution require the contributing extension and editor.
* Configurations requiring ${input:...} or ${command:...} are rejected before variable resolution. Resolving or caching the value in Local first does not make the configuration eligible.
* Editor development mode, per-server sandbox rules, and envFile behavior do not transfer. Review authentication options and working-directory paths in the destination environment.
* Copilot user configuration is read on the host where the harness runs, not forwarded from a different host. Plugin servers are delivered with their plugin rather than duplicated as standalone definitions.

Forwarding is not [automatic migration](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). Migration writes native files and can remove successfully migrated source entries; forwarding leaves the source configuration in place.

When reusing an existing configuration, check these differences:

| Capability | Portable Copilot configuration | Editor-managed configuration |
|------------|--------------------------------|------------------------------|
| Top-level server object | mcpServers | servers |
| Copilot delivery | Read by the runtime | Eligible definitions forwarded by the editor |
| Environment-variable references | ${NAME} or ${NAME:-default} | ${env:NAME} |
| Environment file and input prompts | Not supported | envFile and ${input:...} |
| Development mode and per-server sandboxing | Not supported in this format | dev, sandboxEnabled, and sandbox |

## Editor-managed configuration for Local harness compatibility

feature(local-harness)

The Local harness is deprecated. Use this section only to maintain an existing editor-managed configuration, not to set up a new native Copilot server.

The following schemas and examples apply to the servers format in workspace .vscode/mcp.json or [user-profile](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) mcp.json. These files appear as read-only JSON in the Agent Customizations editor; edit their source file instead. A server using this format might be eligible for forwarding, but editor-specific behavior does not automatically carry over.

## Configuration structure

The following structure applies to the VS Code format. The portable Copilot format uses a separate schema with a top-level mcpServers object.

The configuration file has three main sections:

* "servers": {}: an object that maps server names to their configurations. Each key is the server name, and the value is the server configuration object. Depending on the server type, different fields are required.

* "inputs": []: an optional array of input variable definitions for sensitive information like API keys.

* "sandbox": {}: an optional object that defines file system and network access rules for sandboxed servers. See Sandbox configuration. Only applies on macOS and Linux.

You can use [predefined variables](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md) in the server configuration, for example to refer to the workspace folder (${workspaceFolder}).
