---
title: "Run and manage remote agent sessions: GitHub environments"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Run and manage remote agent sessions: GitHub environments."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-4.md
---

# Run and manage remote agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run and manage remote agent sessions: GitHub environments.

## GitHub environments

feature(github-environments)

Enable remote access on the host and select GitHub Environments to make it discoverable through your GitHub account. Registration doesn't create a new machine or copy your code.

On the client machine, where you want to interact with the remote session:

1. Sign in with the same GitHub account you used to register the host.

1. Open the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md). If needed, select New Session to show the chat input and its Environment picker.

1. Run the Agents: Manage Remote Environments command from the Command Palette.

1. Find the remote host and select Connect on its row.

1. Select the existing session from the sessions list in the Agents window to continue the conversation.

The session's files, tools, and execution remain on the host machine. If you don't see the task, check the selected host and [session filters](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

For other supported Copilot clients, use that client's environment connection controls. Registration makes the machine discoverable; it doesn't guarantee that every client supports the same harnesses, sessions, or actions.

## Start a remote session

Start a new remote session to run a task in a project folder on another machine.

Have the project folder and its required tools available on the host. For GitHub environments or dev tunnels, enable remote access with the antenna button first. You can also start a dev tunnel from the command line.

In the Agents window:

1. Select New Session or press kb(workbench.action.chat.newChat).

1. Open the Environment picker in chat. Select an existing remote environment, or choose GitHub Environments, SSH, or Dev Tunnels to connect to a new one.

Screenshot showing the environment picker in the chat window.

1. Choose a folder on the remote host when prompted, or select one in the workspace picker. Use the folder that contains the project you want the agent to work on.

1. Review the selected [agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) and [permission level](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md). Confirm the host and folder before sending your request.

1. Describe the task, any constraints, and how the agent should check its work. Press kbstyle(Enter) to submit it. Review any tool approval requests before proceeding.

The agent uses the selected folder and tools on the host machine, not the client machine's local workspace. [Review its edits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) before integrating the result.

> [!TIP]
> To verify the connection, ask the agent to report the operating system and current working directory without changing files. Check that the result matches the intended host and project folder before requesting edits.

## Connect via SSH

Prerequisite: the remote machine must be accessible over SSH. VS Code installs the required CLI on the remote machine when needed.

Select SSH in the Environment picker, then select a configured host or enter a connection string, such as user@hostname. Complete any authentication prompts.

Screenshot showing how to select SSH in the environments dropdown when starting a new agent session in the Agents window.
