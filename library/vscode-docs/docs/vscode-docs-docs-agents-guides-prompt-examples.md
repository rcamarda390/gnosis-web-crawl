---
title: "Prompt examples"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/prompt-examples.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Prompt examples."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-prompt-examples-2.md
---

# Prompt examples

> Source: https://code.visualstudio.com/docs/agents/guides/prompt-examples.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prompt examples.

This article provides example prompts for chat in Visual Studio Code across different scenarios and agents. Use these examples as inspiration to craft effective prompts for your own development tasks.

If you are new to using chat in VS Code, learn more about [getting started with chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md) or review [best practices for prompt crafting](by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md).

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Get started with agents">
Follow a hands-on tutorial to build an app with AI agents in VS Code.

* [Start agentic coding tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial.md)

</div>

## Adapt an example to your project

The Chat view examples use the Copilot harness. Select Ask for an explanation without edits, or Agent when you want the agent to make and verify changes.

> [!TIP]
> If you don't see the agent picker, look under Add Context (+) > Agent. To restore the separate picker, uncheck the experimental setting(sessions.chat.experimental.agentsPickerInAttachContextMenu) setting.

Before sending a prompt:

* Select your context. Type # in the chat input and choose a file, folder, or other item from the picker, or use Add Context. Replace sample filenames such as calculator.test.js and styles.css with files in your project. Available context items depend on your session. See [Add context to chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md).
* State the expected result. Adapt the task to your project. For a failure, include the input, expected behavior, and relevant error or test output. Remove secrets from copied output.
* Review before keeping changes. Check tool approval requests, inspect the diff, and run the relevant checks. Treat tests that weren't run as unverified.

## General coding and technology questions

Use the Ask agent to get quick answers about coding concepts, technology topics, and general programming questions.

```prompt-ask
What is a linked list?
```

```prompt-ask
Provide 3 ways to implement a search feature in React.
```

```prompt-ask
Explain the difference between async/await and promises.
```

## Understanding and exploring your codebase

Use the Ask agent with #codebase to understand how your project works, locate specific functionality, or explore code relationships.

For a guided investigation with source references and verification steps, see [Explore a codebase with an agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md).

```prompt-ask
Explain how authentication works in #codebase
```

```prompt-ask
Where is the database connection string configured? #codebase
```

```prompt-ask
How do I build this #codebase?
```

```prompt-ask
Which testing framework is used for #calculator.test.js?
```

## Code generation and editing

Use Agent for multi-file creation and inline chat (kb(inlineChat.start)) for targeted, in-place edits.

For complete workflows in an existing project, see [Add a feature](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature.md) and [Refactor without changing behavior](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-refactor-safely.md).

```prompt
Add a login button and style it based on #styles.css
```

```prompt
Create a meal-planning web app using React and Node.js
```

```prompt
Refactor this code to use async/await
```
