---
title: "AI smart actions in Visual Studio Code: Generate alt text for images in Markdown"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/copilot-smart-actions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI smart actions in Visual Studio Code: Generate alt text for images in Markdown."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions-3.md
---

# AI smart actions in Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/copilot-smart-actions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI smart actions in Visual Studio Code: Generate alt text for images in Markdown.

## Generate alt text for images in Markdown

Use AI to draft an image description, then check it against the image and the surrounding document.

1. Open a Markdown file and put the cursor on an image link.
1. Open the Code Action (lightbulb) menu and select Generate alt text. If the image already has alt text, select Refine alt text.
1. Review the generated description for accuracy, useful context, and unnecessary detail before keeping it.

Screenshot showing the Generate alt text Code Action for a Markdown image link.

The action provides the image as context to inline chat. Verify that the description communicates the image's purpose in your document rather than accepting every detail the model suggests.

## Fix testing errors

Use a failing test as the starting point for an investigation, while preserving the behavior its assertions are meant to check.

1. In the Test Explorer, hover over a failing test.
1. Select Fix Test Failure (sparkle icon).
1. Review the proposed test and implementation changes, then rerun the failed test and related tests.

Before accepting a fix, [identify whether the failure comes from test setup, an incorrect expectation, or an implementation bug](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md). Don't weaken assertions solely to obtain a passing result.

If the action isn't available, attach the failure output and expected behavior to a request in the Chat view.

## Fix terminal errors

When [shell integration](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md) detects a failed command that matches a Quick Fix provider, the terminal can offer AI assistance.

1. Select the Quick Fix (sparkle) icon beside the command.
1. Choose Explain using Copilot to investigate the failure, or Fix using Copilot to get suggested commands.
1. Review the explanation or proposed command, including its arguments and working directory, before running anything.
1. Run the appropriate command and check the result.

Screenshot showing Fix using Copilot and Explain using Copilot in the terminal Quick Fix menu.

Not every failure has a Quick Fix. If none appears, provide the command, relevant output, and expected result in chat.

## Review code

Review a selection for focused feedback, or review local Git changes before committing them. AI review can miss issues and doesn't replace running tests.

### Review a code selection

1. Open the source file and select the code you want to review.
1. Right-click and select Review.
1. Inspect the comments in the Comments panel and inline in the editor.
1. Use the comment actions to apply or discard suggestions. Review any edits and run the relevant checks.

### Review uncommitted changes

This workflow requires access to Copilot code review. Check the [code review requirements](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review). You don't need to create a pull request or install the GitHub Pull Requests extension to use the Source Control review actions.

1. Open the Source Control view (kb(workbench.view.scm)) in your Git repository.
1. Choose the scope to review:
    * Hover over Staged Changes and select Code Review - Staged Changes.
    * Hover over Changes and select Code Review - Unstaged Changes.
    * Use Code Review - Uncommitted Changes in the Source Control title bar, when available, to review both.
1. Follow the findings to the affected code and inspect each suggestion before applying it.
1. Rerun the relevant tests after making changes. Applying a suggestion doesn't commit it.

A useful pre-commit workflow is to review local changes, inspect suggestions, and rerun tests. Then stage only the changes you intend to include and generate a commit message for that scope.

For reviews on GitHub pull requests, follow the [GitHub Copilot code review guide](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review).
