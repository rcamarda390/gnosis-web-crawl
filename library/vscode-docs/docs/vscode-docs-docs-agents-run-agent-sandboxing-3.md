---
title: "Sandbox Copilot agent sessions: Use sandboxing across windows and machines"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Sandbox Copilot agent sessions: Use sandboxing across windows and machines."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-4.md
---

# Sandbox Copilot agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sandbox Copilot agent sessions: Use sandboxing across windows and machines.

## Use sandboxing across windows and machines

Connecting to a remote session doesn't move its commands to your computer. Use the session toggle to change sandboxing for that session on the remote machine. Defaults for new sessions come from the remote machine's effective sandbox configuration.

File paths and network destinations are evaluated where commands run. For example, a local development server on the remote machine isn't a server on your laptop. When saving user-level path permissions, note that those permissions are forwarded to connected Agent Hosts.

## When your organization manages sandboxing

Enterprise-managed sandboxing (Preview) can require sandboxing and restrict file or network access. If policy prevents bypass, the session toggle is locked in the on position. You can't relax those restrictions by changing a local setting or approving a tool call.

If your organization requires sandboxing and the execution environment doesn't support it, commands can't run. Follow the troubleshooting steps or contact your administrator.

Administrators should use [Copilot managed sandbox settings](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) for enforcement. Legacy sandbox device policies don't enforce the same restrictions in the Copilot harness.

## Use sandboxing in Dev Containers

When sandboxing is on for a new [Dev Container session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md), VS Code adds Docker options that let the sandbox run inside the container. A default container doesn't have all of these capabilities. Recreate an existing container with sandboxing on if it was started without them.

> [!CAUTION]
> These Docker options relax the container's isolation from the host. Commands that the agent runs still run inside the sandbox, but other processes in the container don't gain that protection automatically.

<details>
<summary>Docker options used for sandboxing</summary>

| Docker option | Why it is needed |
|---|---|
| --security-opt seccomp=unconfined | Permits system calls that create sandbox namespaces. |
| --security-opt apparmor=unconfined | Permits mount operations used to set up the sandbox. |
| --security-opt systempaths=unconfined | Lets the sandbox mount its own /proc instead of inheriting Docker's masked system paths. |
| --device /dev/net/tun | Lets slirp4netns provide sandbox network access. |

</details>

## Configure file system access

Start with /sandbox policy to see which paths the session can already access. If a command needs an additional folder, prefer a narrow path approval rather than allowing unrestricted file access.

## Choose the scope of a path approval

When offered, Allow sandbox path access and retry? lets you add access and retry the operation inside the sandbox. Check the displayed path and whether the operation needs read-only or read and write access. Approval can cover a folder and its contents, not just the file that triggered the request.

Choose the narrowest scope that meets the task:

| Option | Where access applies |
|---|---|
| Allow for This Session (default) | All chats in this session, including after reload or resume. It doesn't change User or Workspace settings or apply to unrelated sessions. |
| Allow for This Workspace (when available) | Sessions with the same set of workspace folders on the same Agent Host. Access is saved on that host and survives reopening the workspace, without changing settings files. |
| Allow for This User | Saved in local User settings under setting(chat.agent.sandbox.fileSystem.userConfiguredPaths). Applies across sessions and workspaces and is forwarded to connected Agent Hosts. |
| Skip | Declines this request without saving access or a permanent deny rule. |

Path approvals remain subject to organization restrictions. The prompt requires bypass requests to be permitted, but accepting a path approval doesn't approve execution outside the sandbox.

Run /sandbox policy again after approving access to verify the result.
