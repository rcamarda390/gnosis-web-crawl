---
title: "Best practices for using AI in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/best-practices.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Best practices for using AI in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices-2.md
---

# Best practices for using AI in VS Code

> Source: https://code.visualstudio.com/docs/agents/best-practices.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best practices for using AI in VS Code.

This article covers good practices for using AI in Visual Studio Code. Start with a bounded task, provide relevant context, and verify the result. The first sections cover that workflow. Go further with configuration and optimization when you have a recurring need.

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="How AI works in VS Code">
Learn about the agent loop, context window, tools, and other core concepts.

* [Read about core concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md)

</div>

## Pick the right tool for the task

AI in VS Code offers several interaction modes. Choosing the right one for the task at hand saves time and produces better results.

| Tool | Best for | Example |
|------|----------|---------|
| [Inline suggestions](by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions.md) | Staying in the flow while writing code | Inline suggestions, variable names, boilerplate |
| [Inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md) | Targeted, in-place edits without switching context | Refactoring a function, adding error handling |
| [Agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md) | Multi-file changes that require autonomous planning and tool use | Implementing a feature end-to-end |
| [Plan](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md) | Structured planning before implementation | Designing an architecture or migration strategy |
| [Smart actions](by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions.md) | Built-in, specialized one-step tasks | Generating commit messages, fixing errors, renaming symbols |

## Apply the workflow to your project

When you're ready to use an agent in your own project, start with one bounded task in a project you know:

1. Open a trusted project. Commit or stash unrelated work so that you can distinguish the agent's edits from your own changes.

1. Choose a small task and define an observable result. If the approach is unclear, ask questions in chat or use the [Plan role](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md) before implementation.

1. Provide the relevant files, errors, constraints, and existing test commands. For example:

    ```prompt
    Add empty-state text to the results view. Limit changes to the existing
    view and its tests. Follow the current component patterns, run the
    existing tests for this area, and summarize the behavior you verified.
    ```

1. In the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md), select Copilot from the Session Target UI control, select the Agent role, and keep Manual permissions for an interactive first task.

    Keep the other session defaults for your first task. When you need a different setup, change one option at a time so that you can identify its effect.

1. Review each approval request. When the agent finishes, inspect every changed file and run the relevant tests yourself.

1. Commit only the intended changes. If the result is wrong, [choose a recovery action](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md), such as providing focused feedback or restoring a checkpoint.

Stopping a request doesn't undo completed actions. Checkpoints restore affected workspace files and chat history, but they don't reverse completed terminal commands, deployments, or changes to external services. Use Git and the external service's recovery controls for those effects.

For step-by-step guides in an existing project, [explore a codebase](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md), [add a feature](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature.md), or [refactor without changing behavior](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-refactor-safely.md).
