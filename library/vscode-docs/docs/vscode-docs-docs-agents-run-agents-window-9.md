---
title: "Use the Agents window: Run a session in a Dev Container (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Agents window: Run a session in a Dev Container (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-10.md
---

# Use the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Agents window: Run a session in a Dev Container (cont. 2).

## Run a session in a Dev Container (cont. 2)

1. Run Agents: Manage Remote Environments from the Command Palette (kb(workbench.action.showCommands)).
1. In the search box's Filter menu, choose Group By > Type to show the Dev Containers group.
1. Select Create Dev Container on the Dev Containers group. If prompted, choose This Computer or a connected host.

    To create the container on a specific connected host, you can instead use the create action on that host's row.

1. After the container connects, select New Session and choose it in the Environment picker.
1. Choose an available harness and submit your prompt.

Standalone containers persist independently of their sessions. The idle timeout and session cleanup described for project-configured containers don't apply. Disconnecting or marking a session as done doesn't delete the container's files.

> [!CAUTION]
> To remove a standalone container, use Delete on its row in Remote Environments. This deletes the container and its Docker volumes, including workspace files. Save any work you need elsewhere first. Sessions that ran in the deleted container can no longer continue.

To edit or debug the workspace, see [open a standalone container in the editor](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) for extension and WSL requirements.

#### Ask the agent to continue in a new container (Experimental)

To let an agent create a standalone container and continue work there, enable standalone containers and turn on setting(chat.agentHost.devContainer.handoff.enabled), which is off by default. This also provides the remote session tools. You don't need to separately enable setting(chat.remoteSessions.tools.enabled).

In an [Agent Host-backed session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md), describe the task and where the container should run. For example:

## Run a session in a Dev Container (cont. 3)

```prompt
Create a Dev Container on this computer for a Python command-line tool,
then continue implementing the tool in a new session there.
```

Review the container host and the new-session approval before proceeding. By default, the agent creates the container on the current session's host when it supports containers, otherwise on this computer. Name a connected host in your request when its location matters.

The agent starts a new session in the container and links to it from the original conversation. It passes a task summary, not the full conversation history, and doesn't copy the original project's files into the new workspace. The container appears in Remote Environments and follows the same persistence and deletion rules as a manually created standalone container.

## Start a session from a pull request

For a local GitHub-backed workspace, start from an existing pull request to ask questions or continue its changes. The session includes the pull request details, changes, and comments, and uses an isolated worktree that tracks its branch.

1. Group the sessions list by workspace.
1. Hover over the workspace, expand the + (New Session) action, and select New Session from Pull Request.

Screenshot showing the New Session from Pull Request action in the workspace menu.

1. Select a pull request. The session opens with its title and shows its changes in Changes.
1. Ask questions or request revisions. Review, validate, and commit any new changes, then select Sync Changes in the title bar to update the existing pull request branch.

> [!NOTE]
> Pull requests from forks aren't supported and don't appear in the picker.
