---
title: "Sandbox Copilot agent sessions: Configure network access (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Sandbox Copilot agent sessions: Configure network access (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-6.md
---

# Sandbox Copilot agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sandbox Copilot agent sessions: Configure network access (cont. 1).

## Configure network access (cont. 1)

Your organization can enforce narrower network restrictions. Use /sandbox policy to inspect the effective configuration rather than relying on your settings alone.

> [!CAUTION]
> Access to an allowed destination isn't limited to reading data. A command can send workspace content or use available credentials to change resources on that service. Allow only the access the task requires.

## Control approval and fallback behavior

When the sandbox blocks an operation, check what the command needs before changing access:

* A file or folder: use a scoped path approval when offered, or configure a narrow path permission.
* A network destination: review the network settings.
* Access blocked by organization policy: contact your administrator. A tool approval doesn't override policy.

If the command can't run inside the sandbox, the agent can request Allow Outside Sandbox when your settings and organization permit it. This is separate from approving a command or allowing a path.

Use setting(chat.agent.sandbox.allowUnsandboxedCommands) to control these requests:

* true (default): the agent can ask to run outside the sandbox. Where offered, you can approve one operation or the current session.
* false: requests to run outside the sandbox fail instead of prompting. Commands that comply with the sandbox policy can still run.

Prompts for additional sandbox path access also require bypass to be allowed by your settings and managed policy. Allowing requests doesn't automatically approve either path access or unsandboxed execution.

> [!CAUTION]
> Approving execution outside the sandbox removes its file and network restrictions for that operation. A session-wide bypass also removes those restrictions from subsequent terminal commands until you turn sandboxing back on. Prefer a narrow path permission when it can meet the task.

Screenshot showing a prompt to run a command outside the agent sandbox.

## Configure managed servers and credentials

These settings let development tools work inside the sandbox. They can also give processes access to resources beyond your project. Keep only the access the task needs.

## Sandbox MCP and language servers

When sandboxing is on, setting(chat.agent.sandbox.mcpServers) and setting(chat.agent.sandbox.lspServers) both default to true. They sandbox MCP and language servers started or managed for the session.

These controls don't cover servers you start independently. Turning a setting off leaves the corresponding managed server processes outside the sandbox. [Per-server MCP sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md) is a separate feature with different configuration and platform support.

## Limit developer-tool access

setting(chat.agent.sandbox.fileSystem.allowDevToolAccess) defaults to true. It permits reading tool directories on PATH, toolchain directories, developer-tool configuration and caches, including registry tokens. Shared build caches receive read and write access.

Turn it off to remove those automatic permissions, then configure narrower paths as needed. Check /sandbox policy to verify the resulting access.

## Control Git credentials

setting(chat.agent.sandbox.credentials.authenticategit) and setting(chat.agent.sandbox.credentials.authenticategh) both default to true. They let sandboxed processes use your credentials for HTTPS Git operations and the GitHub CLI.

Turn off credential access that the task doesn't need. Authenticated commands can act with the permissions of your account, including making changes on external services.
