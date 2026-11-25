---
title: "Add and use MCP servers in VS Code: Add a server by URL or command"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/mcp-servers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Add and use MCP servers in VS Code: Add a server by URL or command."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers-3.md
---

# Add and use MCP servers in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/mcp-servers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Add and use MCP servers in VS Code: Add a server by URL or command.

## Add a server by URL or command

Provide the publisher's URL or launch command so Copilot knows how to access an existing MCP server. Use a URL for a remote server or a command to start a local server process.

If you already installed a server or connected a connector, continue to use its tools.

For a first server, try the [Microsoft Learn MCP server](https://learn.microsoft.com/en-us/training/support/mcp). It searches official Microsoft documentation and requires no authentication or local runtime.

1. With Copilot selected, run Chat: Open Customizations and select MCP Servers. Select Add Server (+) in the User group.

1. Choose HTTP (HTTP or Server-Sent Events) and enter the server endpoint. For the Microsoft Learn MCP server, use https://learn.microsoft.com/api/mcp.

1. Enter a unique server ID, such as microsoftLearn.

1. Select Global, then Copilot Global. This personal configuration is shared across your workspaces and compatible Copilot experiences on the same host, including Copilot CLI. For sharing within a workspace, see Choose a configuration destination.

    If Copilot Global isn't available, check the [Copilot harness requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

1. Review any server trust requests before accepting them.

For another HTTP server, substitute the publisher's endpoint and follow its authentication instructions. Don't paste credentials into chat or put them in shared configuration. For API keys or configuration copied from another client, check the [authentication and compatibility guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).

<details>
<summary>Add a server with a launch command (stdio)</summary>

For a server that runs as a local process, choose Command (stdio) instead of HTTP and enter the publisher's launch command. Install its runtime where the server runs.

## Add a server by URL or command (cont. 1)

For example, the [Playwright MCP server](https://github.com/microsoft/playwright-mcp) requires Node.js 18 or newer with npx available:

```bash
npx -y @playwright/mcp@latest
```

Use playwright as the server ID and follow the remaining connection steps. For browser tasks that don't require an MCP server, consider the [built-in browser tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md).

</details>

As an alternative to the Agent Customizations editor, run MCP: Add Server from the Command Palette to start the guided flow.

## Use your server's tools

Ask Copilot for a task that needs the connected service, such as finding official documentation for an API. Copilot selects relevant tools, so you don't need to name the server in every request. Naming it explicitly can help when testing a connection or directing a request to a specific service.

Review startup, sign-in, or tool approval requests as they appear. Approve only actions you understand. Depending on the server, you might also encounter:

* Input requests: the server asks for missing information, such as a filter or date range. Don't enter passwords or API keys in these forms. Learn about [server input requests](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md).
* Interactive results (Experimental): [MCP Apps](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md) display forms, visualizations, or other controls alongside a tool result.

### Verify the first tool call

To check your setup, name the server and a low-impact task. For Microsoft Learn:

```prompt
Use the Microsoft Learn MCP tools to find the official documentation for the Kusto Query Language where operator. Summarize its syntax and link to the documentation. Do not change files.
```

Expand the tool call in the conversation. Confirm that it used Microsoft Learn and returned documentation for the Kusto where operator, not a similarly named operator in another language. The answer should reflect that result. A plausible answer without a tool call doesn't verify the connection.

For another server, choose a low-impact task supported by its tools and inspect the result in the same way.
