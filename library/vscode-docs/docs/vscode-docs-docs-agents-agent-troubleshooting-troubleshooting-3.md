---
title: "Troubleshoot AI in Visual Studio Code: View logs for GitHub Copilot"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Troubleshoot AI in Visual Studio Code: View logs for GitHub Copilot."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting-2.md
---

# Troubleshoot AI in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshoot AI in Visual Studio Code: View logs for GitHub Copilot.

## View logs for GitHub Copilot

The GitHub Copilot output channels record connection failures, extension errors, and other runtime information. Increase the log level only while you reproduce an issue because trace logging produces detailed output.

1. Open the Command Palette (kb(workbench.action.showCommands)).
1. Run Developer: Set Log Level and set the GitHub Copilot and GitHub Copilot Chat extensions to Trace.
1. Reproduce the issue.
1. Run Output: Show Output Channels and select GitHub Copilot or GitHub Copilot Chat.
1. Review errors and warnings around the time of the failed action.
1. Run Developer: Set Log Level again and restore the previous log levels.

To switch output channels, use the dropdown on the right side of the Output panel.

## Collect network diagnostics

If Copilot cannot connect, collect diagnostics to identify failed connectivity checks and relevant proxy or network configuration.

1. Open the Command Palette (kb(workbench.action.showCommands)).
1. Run GitHub Copilot: Chat Diagnostics.
1. Review the diagnostic report that opens in an editor.

If a check fails, compare the result with your firewall, proxy, and VPN configuration. A report without failed checks rules out only the connections covered by the report, so continue with the Copilot output channels if the problem persists.

For required domains and network-specific guidance, see [Network and firewall configuration for Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md).

## Troubleshoot MCP servers

If an MCP server or one of its tools is unavailable:

1. Open the Command Palette and run MCP: List Servers.
1. Select the server and review its status.
1. Select Show Output and inspect errors from the failed request.
1. Correct the reported configuration or connection problem.
1. Select Restart Server, and then retry the request.

If the server is running but the model does not invoke its tool, follow [An MCP tool is not being invoked](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md).

For server-specific checks, see [Manage and troubleshoot MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md).

## Report an unresolved issue

If the issue persists, include enough evidence to reproduce and diagnose it:

> [!CAUTION]
> Agent Debug Log exports, Chat Debug output, and Copilot logs can contain prompts, source code, file paths, tool inputs and outputs, and other sensitive data. Review and remove sensitive content before sharing a report. Never include credentials or secrets.

* Ghost text suggestions: Hover over a suggestion and select Send Copilot Completion Feedback.
* Next edit suggestions: Select Feedback from the next edit suggestions menu in the editor gutter.
* Chat and agent issues: Open Help > Report Issue, select VS Code Extension, and then select GitHub Copilot Chat.

Include the VS Code version, clear reproduction steps, the expected and actual result, and the relevant diagnostic output.

## Related resources

* [Debug chat interactions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md)
* [GitHub Copilot frequently asked questions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md)
* [Troubleshooting GitHub Copilot](https://docs.github.com/en/copilot/troubleshooting-github-copilot)
