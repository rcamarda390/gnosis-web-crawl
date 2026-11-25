---
title: "Sandbox Copilot agent sessions: Turn on sandboxing where commands run"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Sandbox Copilot agent sessions: Turn on sandboxing where commands run."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-3.md
---

# Sandbox Copilot agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sandbox Copilot agent sessions: Turn on sandboxing where commands run.

## Turn on sandboxing where commands run

You can control sandboxing from either the Chat view or the Agents window. First check which machine runs the session's commands. For a [remote agent session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md), prerequisites and paths refer to the remote machine, not the computer displaying chat.

<a name="control-sandboxing-for-an-agent-host-session"></a>

## Control sandboxing for the current session

To enable sandboxing for the current session:

1. Check the platform requirements on the machine running the session.

1. In a Copilot session, open the permissions picker and turn on Sandboxing for terminal.

1. Enter /sandbox policy in the chat input to verify the effective restrictions.

The toggle changes only the current session. It doesn't update User or Workspace settings or change other sessions. Your selection persists when you resume the session, unless an organization-managed restriction overrides it.

If the toggle is locked or unavailable, check organization restrictions and the platform requirements. If a required operating system dependency is missing, commands don't silently run without sandboxing.

## Inspect the effective sandbox policy

Run /sandbox policy in the session to check whether sandboxing is active and which file system and network restrictions apply. The report opens in the editor. Select Open Sandbox Policy in the response to reopen it.

Check the execution machine, sandbox state, accessible paths, and network policy. You can run the command while sandboxing is off to confirm that its restrictions aren't active. It doesn't start a model turn or change settings.

Run the command again after changing access to refresh the report. Earlier links also open the latest report for that session. To check the default for new sessions, start a new session and run the command there.

## Check platform availability

Use the operating system where commands run to select the requirements. For WSL or a container, check the Linux environment, not the host desktop.

| Platform | Requirement |
|---|---|
| macOS | macOS 15 or later. No additional sandbox packages. |
| glibc-based Linux and WSL2 | bubblewrap 0.5.0 or later, slirp4netns, util-linux 2.35 or later, and compatible iptables tools. See dependency installation. |
| Windows (Experimental) | Windows 11 with BaseContainer and the required OS updates listed below. |
| Alpine Linux and other musl-based distributions | Sandboxed shell execution isn't supported. Use a supported glibc-based Linux environment. |

WSL1 isn't supported because it lacks the Linux kernel features required by the sandbox.

<details>
<summary>Windows update baselines</summary>

* Windows 11 25H2: [KB5124010](https://support.microsoft.com/en-us/servicing/os/windows-11/2026/09/kb5124010-windows-11-24h2-25h2-update), build 26200.9550 or later.
* Windows 11 26H1: [KB5124006](https://support.microsoft.com/en-us/servicing/os/windows-11/2026/09/kb5124006-windows-11-26h1-update), build 28000.3086 or later.

</details>

On Windows, a proxy, domain restrictions, or credential masking also requires access to the proxy's local listener.

## Set the default for new sessions

Use setting(chat.agent.sandbox.enabled) to choose the default: on or off. The default is off. Start a new session and run /sandbox policy to check the result.

Changing the default isn't the same as changing a session that already has an explicit sandbox selection. Use the session toggle for that session.

<a name="configure-sandboxing-for-an-agent-host-session"></a>
