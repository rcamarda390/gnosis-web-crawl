---
title: "Run and manage remote agent sessions: Manage remote environments (Experimental) (cont. 4)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Run and manage remote agent sessions: Manage remote environments (Experimental) (cont. 4)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-9.md
---

# Run and manage remote agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run and manage remote agent sessions: Manage remote environments (Experimental) (cont. 4).

## Manage remote environments (Experimental) (cont. 4)

To reclaim disk space from agent-managed worktrees on a connected host, use [Worktree Cleanup](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md) in VS Code Insiders. Unlike disconnecting or forgetting a host, cleanup removes selected worktree folders on that host. Review the host identity and preservation rules before confirming.

#### Choose how agents run on a remote

On an SSH host or dev tunnel's row, select More Actions (...) > Configure Agent Run Behavior to choose how agent tasks run:

* Run in the Background: Agents can keep working after you close VS Code on the remote computer.
* Use Remote VS Code: Uses an open editor window on the remote computer when available. Agents stop when that window closes.

Keep the remote computer awake and online with either choice. Selecting a choice doesn't apply it immediately. For a disconnected environment, Save applies the choice the next time you connect without connecting now. For a connected environment, Save and Reconnect applies the choice and reconnects. If reconnection fails, the preference remains saved, but you need to reconnect before continuing.

#### Update a remote server

When a connected host supports server updates and a newer build is available, select More Actions (...) > Update Server on its row.

> [!CAUTION]
> Updating restarts the remote server and interrupts sessions running on it. Save your work or stop active tasks before confirming the update.

For an incompatible server that supports updating, Connect offers Update and Connect. If an update isn't offered, follow the setup guidance for your connection method to update the host.

## Start a chat without a workspace on a remote host

In the installed Agents window, use a chat without a workspace when a task needs the resources or environment of a remote host but doesn't need a repository. The Chat workspace option isn't available in the browser-based interface.

To start a chat without a workspace:

1. Select New Session or press kb(workbench.action.chat.newChat).

1. In the Environment picker, select the connected remote host.

1. In the workspace picker, select Chat instead of a project folder. This option requires a supported harness and environment.

1. Choose an agent harness, enter your prompt, and press kbstyle(Enter).

Select a folder on that host instead when the task needs an existing project.

## Run a session in a remote Dev Container

Run agents inside a container on a connected SSH, Tunnel, or WSL host to use its tools and dependencies without installing them directly on that host. This requires the installed Agents window, a host that supports Dev Container sessions, and Docker installed and running on that host.

* For an existing project, select its remote folder and follow [Use your project's Dev Container](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).
* For a fresh workspace without a project configuration, follow [Create a container without a project](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

The main [Dev Container procedure](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) covers setup, troubleshooting, and the different cleanup behavior of these two choices.
