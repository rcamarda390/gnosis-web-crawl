---
title: "AI smart actions in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/copilot-smart-actions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI smart actions in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions-2.md
---

# AI smart actions in Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/copilot-smart-actions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI smart actions in Visual Studio Code.

Use smart actions for focused AI assistance while you work in the editor, terminal, or Source Control view. Start from an action in the interface instead of writing an initial chat prompt, then review the explanation, suggested command, or code changes it produces.

## Choose an action

| Your task | Action | Where to start |
|-----------|--------|----------------|
| Understand a code selection | Explain | Editor context menu |
| Fix a reported coding error | Fix | Editor context menu or Code Action |
| Choose a better symbol name | Generate New Name Suggestions | Rename Symbol input |
| Describe an image for screen readers | Generate or refine alt text | Code Action on a Markdown image |
| Investigate a failing test | Fix Test Failure | Test Explorer |
| Diagnose a failed command | Explain or fix using Copilot | Terminal Quick Fix |
| Review code before committing | Review | Editor or Source Control view |
| Draft a commit message or PR details | Generate text from changes | Source Control or GitHub Pull Requests extension |
| Resolve a Git conflict | Resolve Conflicts with AI | Conflicted file in the editor |
| Find code by meaning | Search with AI | Search view |
| Find a setting from a description | Show AI-recommended results | Settings editor |

## Before you start

[Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) and open your project. The available actions depend on your account, enabled features, and the current context, such as a selection, diagnostic, failing test, or Git change.

Language-aware actions such as renaming also depend on your project's language support. PR actions require the GitHub Pull Requests extension, and reviewing uncommitted changes requires access to Copilot code review.

Some actions open chat or edit files. Inspect their results before you keep or commit changes, and review any proposed command before running it. If an action doesn't match your task, write your own prompt.

## Explain code

Use Explain when you want to understand a function or unfamiliar block before changing it.

1. Open the source file and select the code you want to understand.
1. Right-click the selection and select Explain.
1. Read the explanation and ask follow-up questions if needed.

Check the explanation against the source. An explanation isn't evidence that the code behaves correctly at runtime.

## Fix coding errors

Use Fix for a reported problem, such as a compiler error or lint warning.

1. Select the code containing the diagnostic.
1. Right-click and select Fix, or open the Code Action (lightbulb) menu and choose the AI Fix action when available.
1. Inspect the resulting diff, then rerun the relevant build, lint check, or test to verify the fix.

Screenshot showing the Fix and Explain Code Actions for a diagnostic in the editor.

If the code produces incorrect results without a diagnostic, provide a reproduction and expected behavior in chat. Follow the workflow to [investigate and fix a bug in your project](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents.md).

## Rename symbols

Use AI name suggestions when a symbol's current name doesn't communicate its purpose.

1. Place the cursor on the symbol and run Rename Symbol (kb(editor.action.rename)).
1. Select Generate New Name Suggestions (sparkle icon) in the rename input if suggestions aren't already shown.
1. Choose a suggestion or edit it, then confirm the rename.
1. Review the changed references to ensure the name fits the symbol's role.

Automatic suggestions depend on your account and the setting(github.copilot.renameSuggestions.triggerAutomatically) setting. You can request suggestions with the sparkle action when it is available.

Screenshot showing AI-generated names in the Rename Symbol input.
