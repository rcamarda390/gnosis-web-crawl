---
title: "Understand agent harnesses: Relate execution environments and code isolation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/agent-harnesses.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand agent harnesses: Relate execution environments and code isolation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses-2.md
---

# Understand agent harnesses

> Source: https://code.visualstudio.com/docs/agents/concepts/agent-harnesses.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand agent harnesses: Relate execution environments and code isolation.

## Relate execution environments and code isolation

The execution environment determines where the harness runs workspace tools and changes code. A Dev Container can run on your machine or on a connected host:

* Your machine: the harness works with a local folder or Git worktree and can access local context, such as test results and terminal output.
* A connected host: the harness runs next to the source code on an SSH, Tunnel, or WSL host. Learn more about [remote agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md).
* A Dev Container: the agent runs workspace tools inside the project's container and uses its configured tools and dependencies. The container can be on your machine or on a supported SSH, Tunnel, or WSL host.
* Cloud infrastructure: the harness works in a managed environment rather than your local VS Code workspace. [Cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions) support interactive work and reconnection.

Diagram showing session execution options grouped by your machine, a connected SSH, Tunnel, or WSL host, and provider-managed cloud infrastructure. Both your machine and a connected host can run sessions directly on the host or inside a Dev Container.

The diagram shows where sessions work on code, not where you connect from or where the language model runs. See [remote sessions and browser access](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) for connection steps. Harness availability depends on the selected environment.

Selecting a Dev Container changes the execution environment, not the harness. For supported hosts, interfaces, and setup, see [run a session in a Dev Container](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

## Relate execution environments and code isolation (cont. 1)

For sessions that offer folder and worktree options, code isolation controls which working directory receives changes. Folder isolation applies edits directly to your current workspace. Worktree isolation gives the session a separate working directory based on committed Git state. For the comparison, requirements, and setup in either interface, see [Work with agents in worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md).

A worktree is a Git code-isolation boundary, not a security boundary. It does not restrict commands, network access, or access to files outside the worktree. Use [agent sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) for operating system-level file system and network restrictions.

## Related resources

* [Choose an agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md)
* [Complete your first task with an agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md)
* [Sessions and handoff](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions.md)
