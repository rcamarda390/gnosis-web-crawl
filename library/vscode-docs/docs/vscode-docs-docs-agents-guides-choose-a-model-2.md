---
title: "Compare and choose models for your coding tasks: Compare models on your code (Preview)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/choose-a-model.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Compare and choose models for your coding tasks: Compare models on your code (Preview)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model-3.md
---

# Compare and choose models for your coding tasks

> Source: https://code.visualstudio.com/docs/agents/guides/choose-a-model.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Compare and choose models for your coding tasks: Compare models on your code (Preview).

## Compare models on your code (Preview)

Use the side by side model comparison functionality in the Agents window when you want to explore alternatives, improve an unsatisfactory result, or choose a model for a recurring task. It runs the same prompt with multiple explicit models in parallel, each in an isolated worktree.

{% action-card title="Explore model comparison options" display="sidebar" %}
Find the full setup instructions and learn how to synthesize a result from multiple attempts.

* [Open the model comparison reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models.md)
{% /action-card %}

## Prepare a small task

For this walkthrough:

* Open a trusted Git repository with at least one commit and a Git remote.
* Make sure you can run the relevant tests. Resolve setup problems before comparing models.
* Preserve unrelated work and commit the starting code. Worktrees don't include your uncommitted changes. See [worktree requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md).

Choose a bounded task with a result you can check. For example, if your app has a profile form:

```prompt
Require a display name of 1 to 50 characters in the profile form.
Reject whitespace-only names and show an inline validation error.
Preserve the existing styling and behavior of other fields.
Add tests for valid, empty, whitespace-only, and overlong names.
Run <test-command> and report the results, including anything you couldn't verify.
```

Replace the example with a task from your project and its actual test command. Keep the prompt, starting commit, harness, project instructions, tools, and permissions the same for each attempt. Start with two or three models, not the entire catalog.

Each attempt and optional judge evaluation uses models and adds to your usage.

> [!CAUTION]
> Check the session's permissions before launching. Allow all skips tool approval prompts. Worktrees separate file changes, not access to your machine or network. Review [agent sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) before running a comparison.

## Run the comparison

1. In the Agents window, select New, choose your repository and the Copilot harness, then open the model picker and select Compare Models.

Screenshot showing the model picker with the Compare Models option selected.

1. Select two or three models. Keep their recommended configurations for your first comparison.

1. To get an automated assessment, select Configure Judge and choose a judge model. Otherwise, compare the attempts yourself.

1. Select Done, enter your task prompt, and select Run N Attempts.

The attempts run concurrently. You can open each session to inspect its progress and changes. For additional setup options, including synthesis, see the [model comparison reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models.md).
