---
title: "Run and manage remote agent sessions: Make a host available for remote access"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Run and manage remote agent sessions: Make a host available for remote access."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-3.md
---

# Run and manage remote agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run and manage remote agent sessions: Make a host available for remote access.

## Make a host available for remote access

Enable remote access to start or continue agent sessions from another device while the project, tools, and execution stay on the host machine. Remote clients can access its Agent Host-backed sessions, such as a Copilot session. Local harness sessions feature(local-harness) and older extension-host sessions aren't shared this way.

Run these steps on the host machine to make it available for remote access.

In the Agents window, you can alternatively use the Experimental sharing setup form to compare connection methods before starting sharing.

If you're already connected to an SSH host, WSL distribution, or dev tunnel, you can instead share that remote as a GitHub environment from the client machine.

1. On the host machine, open the Agents window, or use an Agent Host-backed session in the Chat view in an editor window.

1. Open Remote Connections (antenna icon) in the Agents window title bar or the Chat view input area.

Screenshot showing the Remote Connections menu with GitHub Environments selected and the registered environment name.

1. Choose a connection method to start sharing.

    * GitHub Environments feature(github-environments): Register the host as a GitHub environment for access from supported Copilot clients.
    * Dev Tunnels: Allow remote access from VS Code or the browser-based Agents window.

1. Complete any sign-in or confirmation prompts.

From the client machine, continue an existing session or start a remote session for a new task. To stop remote access, select Off in the same Remote Connections menu. This doesn't stop running agent tasks.

## Make a host available for remote access (cont. 1)

> [!IMPORTANT]
> Remote connections enable access to the host's supported sessions, tools, and workspace resources, not just the current conversation. With GitHub environments, session actions are mirrored to GitHub for catalog and history storage, and conversation content is not end-to-end encrypted. Review [remote connection security](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md) before enabling access.

## Continue an existing remote session

Connect to the host that owns the session through GitHub environments, SSH, or a dev tunnel. After connecting, select the existing session from the Agents window [sessions list](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

Connecting to a host doesn't by itself reopen a conversation. To continue a task, select its existing session rather than submitting the task as a new prompt.

To manage its customizations, keep the remote session selected and open Customizations. The editor uses that session's harness and remote workspace. It can show both host-owned customizations and supported customizations supplied by your connected client. Changes aren't necessarily limited to the selected session. See [Manage customizations for remote sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).
