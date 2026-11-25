---
title: "AI smart actions in Visual Studio Code: Search settings with AI"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/copilot-smart-actions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI smart actions in Visual Studio Code: Search settings with AI."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions-3.md
---

# AI smart actions in Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/copilot-smart-actions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI smart actions in Visual Studio Code: Search settings with AI.

## Search settings with AI

Describe the outcome you want when you don't know a setting's name.

1. Open the Settings editor (kb(workbench.action.openSettings)).
1. Search for an outcome, such as increase text size.
1. When AI results are available, select Show AI-recommended results (sparkle icon) in the search field.
1. Read each setting's description and check whether you are changing user or workspace settings before updating its value.

The setting(workbench.settings.showAISearchToggle) setting defaults to true. It controls whether this toggle is shown, not whether a particular query has AI results. The toggle also requires natural-language settings search and AI features to be available.

Screenshot showing the Show AI-recommended results toggle in the Settings editor.

## When to write your own prompt

Use a smart action when its predefined task matches what you need. Write your own prompt when you need to describe a different outcome or add specific requirements.

Choose where to work based on the scope of your task:

* A focused edit to selected code: use [inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md). For example, select a function and ask to refactor it.

* A task involving several files or steps: use the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) or Agents window. For example, ask an agent to [add and run tests](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md) using your project's framework while leaving implementation code unchanged.

If a smart action already opened chat, add follow-up instructions in that conversation. You don't need to start over to refine its result.

## Related resources

* [Choose AI features for your task](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-features-cheat-sheet.md).
* [Configure AI for your codebase](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md).
