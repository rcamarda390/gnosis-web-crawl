---
title: "Manage and troubleshoot MCP servers: Troubleshoot MCP servers (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/manage-mcp-servers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage and troubleshoot MCP servers: Troubleshoot MCP servers (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers-4.md
---

# Manage and troubleshoot MCP servers

> Source: https://code.visualstudio.com/docs/agents/run/manage-mcp-servers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage and troubleshoot MCP servers: Troubleshoot MCP servers (cont. 1).

## Troubleshoot MCP servers (cont. 1)

| Symptom | What to check |
|---------|---------------|
| The server is missing or changes don't appear. | Confirm the selected harness, workspace, and configuration source. Check the [configuration format and schema](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md), including forwarding restrictions. |
| A stdio server fails to start. | Check the command, arguments, runtime installation, and PATH in the execution environment. A command available locally might be missing remotely. |
| Startup is blocked by trust. | Review the server configuration and Workspace Trust. Don't bypass restricted mode for a repository you haven't reviewed. |
| A Docker stdio server exits or doesn't connect. | Check its arguments. Don't use detached mode (-d), because the client needs the stdio connection. |
| An HTTP server fails to connect or authenticate. | Check the endpoint and network access. Follow the publisher's sign-in instructions and inspect authentication errors without exposing credentials. |
| An enterprise restriction blocks a server. | Ask your administrator to check the [managed MCP allowlist and registry precedence](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md). For editor-managed servers, registry membership alone does not override a managed allowlist. Deny rules and explicit MCP disablement still apply. Local configuration can't override organizational restrictions. |
| The server runs, but its tools aren't available. | Check that the server is enabled, supports the selected harness, and exposes the expected tools. Review [available tool selection](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md). |
| A tool is available, but the agent doesn't call it. | Follow [An MCP tool is not being invoked](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md) to inspect tool selection and the request. |

## Troubleshoot MCP servers (cont. 2)

After correcting the cause, restart the server and retry a request that needs its tools. Inspect the returned tool output to verify that it contains the expected result, not only that startup succeeded.

## View server output

In the Agent Customizations editor, open MCP Servers, select the server's ellipsis (...) menu, and choose Show Output. The Output view opens with that server's output channel selected.

Alternatively, run MCP: List Servers, select the server, and choose Show Output.

If the problem persists, report it to the server publisher with the error, relevant configuration, execution environment, and reproduction steps. Redact tokens, authorization headers, and other sensitive values from configuration and logs before sharing them.

## Related resources

* [MCP configuration reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md)
* [Agent security](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)
