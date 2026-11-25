---
title: "Inline suggestions from GitHub Copilot in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/ai-powered-suggestions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Inline suggestions from GitHub Copilot in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions-2.md
---

# Inline suggestions from GitHub Copilot in VS Code

> Source: https://code.visualstudio.com/docs/editing/ai-powered-suggestions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Inline suggestions from GitHub Copilot in VS Code.

Use inline suggestions when you want to keep writing code yourself, with help completing code, comments, or tests and making related edits. GitHub Copilot suggests changes in the editor as you type. You review each suggestion and decide whether to accept it, accept part of it, or keep typing.

Copilot uses your existing code as context for two kinds of suggestions:

* Ghost text suggestions: Dimmed text at your cursor suggests how to complete the code you're writing.

* Next edit suggestions: Based on your recent edits, Copilot suggests another change and where to make it.

You don't need to start a chat for inline suggestions. You can also combine them with chat and agents as your task changes.

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Get started with AI">
Follow a hands-on tutorial to build your first app with AI in VS Code.

* [Start tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial.md)

</div>

## Prerequisites

* Visual Studio Code installed on your machine. Follow these steps to [set up VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-getstarted-overview.md).
* Access to a GitHub Copilot subscription. Follow these steps to [set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md). You can set up Copilot Free to get a monthly allowance of inline suggestions and AI credits.

## Getting your first suggestions

Copilot offers dimmed *ghost text* suggestions as you type: sometimes the completion of the current line, sometimes a whole new block of code.

Screenshot showing a JavaScript function suggested as dimmed ghost text.

Try completing a small JavaScript function in a temporary file. Suggestions vary, so check the behavior rather than expecting an exact implementation.

1. Create and save a file named inline-suggestions-practice.js in a temporary folder. Add this comment and function stub:

    ```javascript
    // Sum the numbers in the array. Return 0 for an empty array.
    function sumNumbers(numbers) {
    }
    ```

1. Place the cursor after the opening { and press kbstyle(Enter) to start a line inside the function. Pause for a suggestion.

    If no suggestion appears, run Trigger Inline Suggestion from the Command Palette (kb(workbench.action.showCommands)). If it still doesn't appear, check the [inline suggestion troubleshooting steps](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md).

1. Review the suggested code. Press kbstyle(Tab) to accept it, or kbstyle(Escape) to dismiss it.

    To accept only part of a suggestion:

    * Use kb(editor.action.inlineSuggest.acceptNextWord) to accept the next word.
    * Run Accept Next Line Of Inline Suggestion from the Command Palette (kb(workbench.action.showCommands)) to accept the next line.

1. When the function is complete, copy it and these calls into a browser's JavaScript console, or run them in your existing JavaScript runtime. Compare the output with the comments:

    ```javascript
    console.log(sumNumbers([1, 2, 3])); // 6
    console.log(sumNumbers([]));        // 0
    console.log(sumNumbers([-2, 5]));   // 3
    ```

## Getting your first suggestions (cont. 1)

If a result differs, correct the code yourself or use [inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md) to describe the failing case, then repeat the checks. For changes to project code, run the relevant tests before relying on an accepted suggestion.

## Alternative suggestions

For a given input, Copilot might offer more than one suggestion. Hover over the suggestion to see the toolbar, then use its next and previous controls to compare alternatives.

Hovering over inline suggestions enables you to select from multiple suggestions
