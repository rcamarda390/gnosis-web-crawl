---
title: "AI settings reference: Approvals and permissions (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Approvals and permissions (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-10.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Approvals and permissions (cont. 2).

## Approvals and permissions (cont. 2)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.tools.terminal.blockDetectedFileWrites) feature(terminal-block-detected-file-writes)<br/>Configure approval for detected file writes in the integrated terminal tool. It doesn't configure the default or Agent Host custom Copilot shell tool. | outsideWorkspace |
| setting(github.copilot.chat.additionalReadAccessFolders)<br/>Grant read-only access to additional folders outside the current workspace for built-in agent tools. | [] |
| setting(github.copilot.chat.claudeAgent.allowDangerouslySkipPermissions) <br/>Bypass all permission checks for the Claude agent. Only enable this in isolated sandbox environments. | false |

## Sandboxing and network access

The sandbox settings below apply to Copilot harness sessions that use the default tools. Defaults, paths, and platform behavior refer to the machine where commands run, including for remote sessions. Local harness sessions feature(local-harness) and custom terminal tools have separate compatibility settings.

## Sandboxing and network access (cont. 1)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.agent.sandbox.enabled)<br/>Control [sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) on all platforms. Possible values are off and on. | off |
| setting(chat.agent.sandbox.network.allowNetwork)<br/>Permit external network access for sandboxed processes. | true |
| setting(chat.agent.sandbox.network.allowLocalNetwork)<br/>Permit sandboxed processes to access local network resources. | false |
| setting(chat.agent.sandbox.allowUnsandboxedCommands)<br/>Allow the agent to request confirmation to run a command outside the sandbox when sandbox restrictions block it. | true |
| setting(chat.agent.sandbox.fileSystem.userConfiguredPaths)<br/>Configure additional execution-host paths with readwritePaths, readonlyPaths, and deniedPaths arrays. Denied access takes precedence over read-only access, which takes precedence over read-write access. The working directory is granted automatically. | { "readwritePaths": [], "readonlyPaths": [], "deniedPaths": [] } |
| setting(chat.agent.sandbox.fileSystem.allowDevToolAccess)<br/>Grant access to directories, configuration, and caches for developer tools. These locations can include credentials such as package registry tokens. | true |
| setting(chat.agent.sandbox.mcpServers)<br/>Apply sandboxing to MCP servers launched or managed for the session when sandboxing is enabled. | true |
| setting(chat.agent.sandbox.lspServers)<br/>Apply sandboxing to language servers launched or managed for the session when sandboxing is enabled. | true |
| setting(chat.agent.sandbox.credentials.authenticategit)<br/>Provide Git authentication to sandboxed processes. | true |
| setting(chat.agent.sandbox.credentials.authenticategh)<br/>Provide GitHub CLI authentication to sandboxed processes. | true |
