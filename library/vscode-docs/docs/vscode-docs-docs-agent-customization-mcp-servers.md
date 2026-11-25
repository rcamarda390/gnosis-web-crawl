---
title: "Add and use MCP servers in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/mcp-servers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Add and use MCP servers in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers-2.md
---

# Add and use MCP servers in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/mcp-servers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Add and use MCP servers in VS Code.

Add an MCP server when Copilot needs tools or data that aren't already available, such as querying a database or searching a documentation service. [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) connects agents to these tools and data sources.

Choose how to add the capability you need:

* Connect a supported service: use a [Copilot connector](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) feature(copilot-connectors). GitHub manages configuration and authentication without local server setup.
* Find a published integration: browse servers or [install an agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) that bundles MCP tools.
* Add a server directly: use a publisher's URL or launch command.

## Before you start

* [Enable AI features](by-subject/vscode-docs/docs/vscode-docs-docs-getstarted-overview.md) and open a local project folder in VS Code.
* Select Copilot in the Session Target dropdown. The connection example below uses a personal configuration.

> [!CAUTION]
> Local MCP servers can run code on your machine, and tools can access services using your permissions. Review the publisher, command or endpoint, and requested access before installing or starting a server. Learn about [MCP server trust](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md).

## Find and install a server

### Discover servers in the Customization Marketplace (Preview)

Use the [Customization Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) to find existing server integrations:

1. Run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)) and select Browse.

1. Select GitHub Feed from the source menu and search by name or with @type:mcp.

1. Review the publisher, server capabilities, and setup requirements, then select Install when available.

1. Complete the publisher's setup and use the server's tools.

GitHub Feed is Experimental and requires a harness that provides marketplace search. Availability also depends on organization policy. If discovery or automatic installation isn't available, add the publisher's URL or command instead.

You can also select a plugin marketplace and [install a plugin that bundles MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). Adding a marketplace makes its plugins available to browse but doesn't install them.

<details>
<summary>Other discovery and installation options</summary>

* Run MCP: Browse MCP Servers to open server discovery.
* To import configuration from another application, run MCP: Add Server and choose Add from another application. See [supported discovery sources](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).
* If you have a package or image name, run MCP: Add Server and choose NPM Package, Pip Package, or Docker Image when available. Model assistance generates a configuration. Review its command, publisher, and credential requirements before accepting it, and install the required runtime.

</details>

<a name="add-an-mcp-server"></a>
<a name="add-a-server-from-the-agent-customizations-editor"></a>
