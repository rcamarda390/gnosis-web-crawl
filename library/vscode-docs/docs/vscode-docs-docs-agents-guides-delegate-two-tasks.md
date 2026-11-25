---
title: "Delegate two tasks without mixing their changes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Delegate two tasks without mixing their changes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks-2.md
---

# Delegate two tasks without mixing their changes

> Source: https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Delegate two tasks without mixing their changes.

When two coding tasks are independent, you can assign each to an agent and let both run while you review their progress. Separate conversations keep instructions focused, but they don't necessarily keep file changes separate.

In this guide, you choose two changes in your own repository, run them in separate Git worktrees, review each result, and integrate and retest the combined change. You define the tasks and their acceptance criteria first, then use them throughout the workflow. No sample project is required.

## Prerequisites

To follow this guide, you need:

* Visual Studio Code with [AI features set up](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md).
* Access to the Copilot harness in either the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) or the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md). The editor workflow requires VS Code Insiders with [editor worktree support](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) feature(editor-worktrees) enabled.
* A local Git repository with at least one commit, a working development environment, and existing tests.
* Experience completing a single agent-assisted task. If you're new to agents, start with the [agents quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md).

## 1. Separate the work

Choose two small changes from your backlog and label them task A and task B. Each task must be implementable and testable against the current code, without waiting for the other task.

Create a brief for each task with the following details. You use these briefs to write the delegation prompts and review the results.

| Detail | What to record |
|---|---|
| Outcome | The observable change you want, such as an input that must produce a particular result. |
| Allowed files | The implementation and test files the agent can edit. |
| Acceptance criteria | The behavior or test results that prove the task is complete. |
| Behavior to preserve | Existing behavior that must remain unchanged. |
| Out of scope | Files and changes the agent must avoid, including the other task's implementation. |
| Validation | Existing test commands and any manual checks needed to verify the result. |

For example, a parsing fix in a utility and a validation-message change in an unrelated form might be independent. These are examples of task boundaries, not features your project needs. Choose work that matters in your repository.

Compare the two briefs before you continue:

1. Check that each task has a distinct set of files and can be validated on its own.
1. Identify shared files that neither task should change, such as dependency manifests, API contracts, generated files, and shared styles.
1. Check whether either task depends on the other's output. If so, choose a different pair or complete the prerequisite first.

Different files don't always mean independent work. If both tasks need a new API response shape, complete and validate that shared change first. Don't ask two agents to design it independently.

Check your task definitions: You should be able to explain what success looks like for each task without referring to work the other agent will do.
