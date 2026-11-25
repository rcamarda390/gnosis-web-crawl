---
title: "AI features cheat sheet"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI features cheat sheet."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-features-cheat-sheet-2.md
---

# AI features cheat sheet

> Source: https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI features cheat sheet.

Find the AI feature in Visual Studio Code that fits your task, take the first action, and follow the linked guide when you need more detail.

The agent examples use the [Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) in the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md), unless noted otherwise. New to agents? [Complete your first task with recommended defaults](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md). Available features depend on your model, account, and organization policies.

Jump to:

* Choose a feature.
* Review and recover.
* Shortcuts and commands.
* Improve responses.
* Customize and scale up.

<a name="access-ai-in-vs-code"></a>
<a name="editor-ai-features"></a>
<a name="scaffold-a-new-project"></a>
<a name="source-control-and-issues"></a>
<a name="search-and-settings"></a>
<a name="chat-experience-in-vs-code"></a>
<a name="planning"></a>
<a name="generate-tests"></a>

## Choose a feature

Select Ask or Agent in chat, type /plan to plan a change, or select code and press kb(inlineChat.start) for inline chat. Adapt the examples to your project and [attach relevant code or error output](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md).

| Task | Feature | Example prompt |
|---|---|---|
| Understand code without changing it | [Ask](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md) | "Where is sign-in validated?" |
| Plan a change or feature | [Plan](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md) | "/plan Add pagination without breaking existing clients" |
| Build, fix, or test | [Agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature.md) | "Fix this failure and run the relevant tests." |
| Edit selected code inline | [Inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md) | "Handle empty input without changing other behavior." |
| Validate a web app | [Browser tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md) | "Submit an empty form and verify the validation message." |
| Work in a desktop app | [Computer use](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) feature(computer-use). Requires setup in a local Copilot session on macOS or Windows. | "Find this app's export options without changing its settings." |

For assistance without writing a prompt:

* Complete code as you type: Review [inline suggestions](by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions.md), then press kbstyle(Tab) to accept or kbstyle(Escape) to dismiss them. [Next edit suggestions](by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions.md) propose related changes based on edits you make.
* Write a commit message: Select the sparkle beside the Source Control message input to [generate a message](by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions.md), then review it.

<a name="review-code-experimental"></a>
