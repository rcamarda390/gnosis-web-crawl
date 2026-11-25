---
title: "Run and manage remote agent sessions: Connect via dev tunnel"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Run and manage remote agent sessions: Connect via dev tunnel."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-5.md
---

# Run and manage remote agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run and manage remote agent sessions: Connect via dev tunnel.

## Connect via dev tunnel

Prerequisite: a dev tunnel is already running on the host machine. Enable Dev Tunnels through Remote Connections, or start a tunnel from the command line.

> [!IMPORTANT]
> Ensure your dev tunnel requires authentication (GitHub or Microsoft account). If the tunnel allows anonymous access, anyone who discovers the URL can reach your machine and start agent sessions. With auto-approval enabled, those sessions can execute commands with your credentials. For more information, see [remote connection security](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md).

Select Dev Tunnels in the Environment picker, choose your account type, then select the active tunnel from the list.

Screenshot showing how to select Tunnels in the environments dropdown when starting a new agent session in the Agents window.

## Use the Agents window in the browser

Use the browser-based Agents window to access remote sessions from a device with a browser, without installing Visual Studio Code on that device. The agent and its project stay on the host machine.

Prepare the host using one of these methods (the browser doesn't connect directly over SSH):

* GitHub environments feature(github-environments): Enable remote access on the host with GitHub Environments. If it's already registered, you don't need to start a dev tunnel.
* Dev tunnel: Enable Dev Tunnels through Remote Connections, start a tunnel from the command line, or use one that's already running.

Then, on the device you want to connect from:

1. Open the [browser-based Agents window](https://vscode.dev/agents).

1. Sign in with Continue with GitHub when prompted. For a GitHub environment, use the same account that registered the host. For a dev tunnel, authenticate with the account that owns the tunnel when prompted for tunnel access.

1. Select the host in the sidebar's host picker. On mobile, the host picker is in the title bar of the new-session screen.

1. If the selected host is Disconnected, use its connection control to connect. On larger layouts, you can also select Connect from the host picker's menu.

1. Choose what you want to do:

    * Continue a task: Select its existing session from the sessions list, review the conversation, and send a follow-up.
    * Start a new task: Start a new session, choose a folder on the host and an available agent, then enter your task. Check the selected host and folder before sending the prompt.

## Set up a dev tunnel

Skip this step if you use GitHub environments or already have a tunnel running.

On the host machine, open a terminal and run:

```bash
code tunnel
```

For VS Code Insiders, use code-insiders tunnel instead. Complete the GitHub or Microsoft authentication prompts if this is your first tunnel. Tunnels require authentication by default.

Leave the tunnel running, then follow the browser connection steps or start a session in the installed app. For more setup options, see [Developing with Remote Tunnels](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md).

## Host management

The host picker scopes the sessions list to the selected machine. Selecting a host and connecting to it are separate actions.

Use Re-discover Hosts if a machine is missing. If a host is Disconnected, check that its tunnel or environment sharing is running and that the host is reachable, then reconnect. Disconnected doesn't necessarily mean that the remote machine is powered off.

In the browser, GitHub environments can connect automatically when available and setting(chat.remoteAgentHostsAutoConnect) is on. They don't require the prior connection history used by the installed app. Explicitly disconnecting suppresses automatic reconnection until you connect again.

If a connection drops during a session, let automatic recovery complete or reconnect through the host's connection control. Reopen the existing session to continue its conversation rather than starting a replacement.
