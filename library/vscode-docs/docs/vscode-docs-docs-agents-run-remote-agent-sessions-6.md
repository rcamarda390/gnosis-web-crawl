---
title: "Run and manage remote agent sessions: Manage remote environments (Experimental)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Run and manage remote agent sessions: Manage remote environments (Experimental)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-7.md
---

# Run and manage remote agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run and manage remote agent sessions: Manage remote environments (Experimental).

## Manage remote environments (Experimental)

Use the Remote Environments editor in the installed Agents window to find and manage your remote machines in one place. This editor is optional; you don't need to open it to follow the connection steps above.

You can also [create and manage standalone Dev Containers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) here, on this computer or a connected host. Unlike a connection to an existing machine, each standalone container provides a new workspace with its files in a Docker volume.

The This Computer section manages how this computer is shared. It requires setting(sessions.chat.experimental.remoteEnvironmentsThisComputer), which is on by default. With the default sharing controls, choose GitHub Environments (when available), Dev Tunnels, or Off, or select Rename Sharing Name to change the name other clients see. Alternatively, use the Experimental sharing setup form to choose a method before applying it. Local sessions continue to run on this computer whether sharing is on or off.

The Other environments table lists known SSH hosts, dev tunnels, and WSL distributions on Windows. When support for GitHub environments is available and enabled, it also lists your registered machines, including offline ones. These are user-shared machines, not the managed environments used by cloud sessions.

Remote environment management requires setting(sessions.chat.experimental.environmentPicker), setting(sessions.chat.experimental.environmentPickerManageRemotes), and setting(chat.remoteAgentHostsEnabled). All three settings are on by default.

Screenshot showing the Remote Environments editor in the Agents window.

#### Open remote environment management

## Manage remote environments (Experimental) (cont. 1)

Run Agents: Manage Remote Environments from the Command Palette (kb(workbench.action.showCommands)), or select Manage Remote Environments from Remote Connections (antenna icon) in the title bar or the sessions list More Actions (...) menu.

You can also open the editor from the Environment picker:

1. Create a new chat or session in the Agents window.

1. Open the Environment picker and select Manage.

Screenshot showing the Environment picker and its Manage entry.

#### Share this computer with the setup form (Experimental)

To compare connection methods before starting sharing, enable setting(sessions.chat.remoteEnvironments.sharingSetup). This Experimental setting is off by default and requires the This Computer section to be enabled.

On the host machine:

1. Open remote environment management.
1. In This Computer, select Share This Computer.
1. Choose a connection method and review the sharing name. Selecting a method alone doesn't start sharing.
1. Select Start Sharing and complete any sign-in or confirmation prompts.

From the client machine, continue an existing session or start a remote session. Sharing enables access to the host's supported sessions, tools, and workspace resources. Review [remote connection security](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md) before starting sharing.

To switch methods, select Change Connection Type next to Stop Sharing, choose another method, then select Switch Method. Switching stops sharing with the current method before starting the new one.

To end remote access, select Stop Sharing. This doesn't stop running agent tasks. If a sharing change fails, select Open Sharing Log in the error message for details.

Turning off setting(sessions.chat.remoteEnvironments.sharingSetup) restores the previous Off, GitHub Environments, and Dev Tunnels controls.
