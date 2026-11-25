---
title: "Use the Agents window: Run a session in a Dev Container"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Agents window: Run a session in a Dev Container."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-9.md
---

# Use the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Agents window: Run a session in a Dev Container.

## Run a session in a Dev Container

Use a Dev Container to run the agent with tools and dependencies inside a container rather than directly on its host. Containers can run on this computer or on a configured SSH, Tunnel, or WSL host. These workflows aren't supported in the VS Code for the Web.

Choose the starting point that fits your task:

* Use your project's Dev Container to work with its existing files and configuration.
* Create a container without a project for a fresh Ubuntu workspace.
* Ask the agent to continue in a new container to hand off a task to a new session.

#### Use your project's Dev Container

Before starting:

* [Install and run Docker](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) on the host that contains the folder, with its CLI on PATH.
* Add a [Dev Container configuration](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md) at .devcontainer/devcontainer.json or .devcontainer.json.
* For remote folders, [configure the connection](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) to a host that supports Dev Container sessions.

1. Select New Session.
1. In the workspace picker, expand the eligible folder's menu and select Use Dev Container. The workspace label gains the - Dev Container suffix.
1. Choose an available harness and submit your prompt.

To switch back before starting, select Use This Computer or Use Remote Host from the folder menu. Dev Container sessions edit the container workspace directly and don't support New Worktree. For command restrictions, see [sandboxing in Dev Containers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md).

## Run a session in a Dev Container (cont. 1)

If startup fails, check the workspace-specific Dev Container Output channel. The picker option isn't available for unsupported hosts or folders nested inside another remote environment. Dev Container support is on by default through setting(chat.agentHost.devContainer.enabled).

Idle containers stop after five minutes when no session is working, waiting for input, or holding an unsent draft. Continuing a session restarts the container without losing the conversation. Change the timeout with setting(chat.agentHost.devContainer.idleTimeout) (300 seconds by default, 0 to turn off automatic shutdown). Marking sessions as done or deleting them can still remove the container.

Restarting an existing container is different from rebuilding or replacing it. To keep container-stored chat sessions across replacements, enable setting(chat.agentHost.devContainer.stateVolume.enabled) before creating the container. See [Preserve chat sessions across rebuilds](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md) feature(dev-container-state-volume), especially the warning about the first rebuild of an existing container.

#### Create a container without a project (Experimental)

Create a standalone Ubuntu container when you need a fresh workspace without an existing project folder or devcontainer.json. Its files stay in a Docker volume on the machine that runs the container.

Before starting, [install and run Docker](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) on the intended host, with its CLI on PATH. For a remote host, [connect to it](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) first. For WSL, Docker must be available inside the distribution.

Enable setting(chat.agentHost.devContainer.environments.enabled), which is off by default. Keep setting(chat.agentHost.devContainer.enabled) and setting(chat.remoteAgentHostsEnabled) enabled.
