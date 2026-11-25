---
title: "Agent Host architecture: Where sessions run"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/agent-host.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent Host architecture: Where sessions run."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host-3.md
---

# Agent Host architecture

> Source: https://code.visualstudio.com/docs/agents/concepts/agent-host.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent Host architecture: Where sessions run.

## Where sessions run

The Agent Host runs next to the workspace: on your machine, inside a Dev Container, or on a remote machine. Workspace file edits and commands use the environment that contains the host. This does not determine where the language model runs.

The Agents window can connect to an Agent Host on the same machine or on a connected SSH, Tunnel, or WSL host. SSH and dev tunnels provide VS Code-specific access to a remote host. A dev tunnel also supports the [browser-based Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md), where the browser is a client, not the host that runs the session.

[GitHub environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) feature(github-environments) extend continuity across supported Copilot clients. Register an existing machine with your GitHub account to access its agent sessions from VS Code, the GitHub Copilot app, Copilot CLI, GitHub.com, or GitHub Mobile. Supported sessions and actions differ by client. Registration doesn't move the workspace or provision compute, and the host must remain running.

The following diagram illustrates local, container, and dev tunnel deployments.

Screenshot showing desktop and browser clients connecting to Agent Hosts. The desktop client can use a host workspace or a Dev Container, while the browser connects to a development machine through a dev tunnel.

Clients display and control sessions. The Agent Host owns them. Desktop and browser clients can connect to the same tunnel host.

For a Dev Container session, the Agent Host runs inside the project's container. The container can run on your machine or on a supported SSH, Tunnel, or WSL host, while the Agents window remains on your machine. Workspace file edits and commands use the tools and dependencies inside the container, rather than those installed directly on the source host.

## Where sessions run (cont. 1)

Dev Container execution is an environment choice, not a different harness. See the [session execution options diagram](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md) for how local, connected-host, container, and cloud execution relate. For setup steps, see [Run an agent session in a Dev Container](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

Like [VS Code Remote Development](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md), the user interface stays on the client while workspace operations run close to the source code and development tools.

The Cloud target is a separate choice that uses provider-managed infrastructure. [Cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions) run the Copilot runtime in a managed environment that you can reconnect to from a client. Unlike registering your own machine as a GitHub environment, this provisions cloud execution.

<a name="self-contained-with-optional-client-tools"></a>
