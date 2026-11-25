---
title: "Use tools with agents: Troubleshoot Local tools"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use tools with agents: Troubleshoot Local tools."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools-5.md
---

# Use tools with agents

> Source: https://code.visualstudio.com/docs/agents/run/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use tools with agents: Troubleshoot Local tools.

## Troubleshoot Local tools

<details>
<summary>The request reports more than 128 tools</summary>

If a Local request reports Cannot have more than 128 tools per request, select Configure Tools and deselect unneeded tools or MCP servers. The experimental setting(github.copilot.chat.virtualTools.threshold) setting controls when to group tools for on-demand discovery. Setting it to 0 turns that grouping off.

</details>

<details>
<summary>The integrated terminal uses a different shell</summary>

The Local terminal tool relies on [shell integration](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md) to track commands and their output. It avoids cmd on Windows and sh on macOS and Linux because those shells don't support shell integration. Prefer PowerShell on Windows or bash or zsh on macOS and Linux.

To override the integrated tool's shell, use setting(chat.tools.terminal.terminalProfile.windows), setting(chat.tools.terminal.terminalProfile.osx), or setting(chat.tools.terminal.terminalProfile.linux). These settings don't configure the default Copilot shell.

</details>

## Related resources

* [Manage approvals and permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md)
* [Look up Local tool names and context references](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-tools-reference.md)
* [Security considerations for using AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)
