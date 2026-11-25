---
title: "Best practices for using AI in VS Code: Write effective prompts"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/best-practices.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Best practices for using AI in VS Code: Write effective prompts."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices-3.md
---

# Best practices for using AI in VS Code

> Source: https://code.visualstudio.com/docs/agents/best-practices.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best practices for using AI in VS Code: Write effective prompts.

## Write effective prompts

The quality of AI responses depends on the clarity and specificity of your prompt. Writing requests with a clear goal, constraints, and relevant context is often called *prompt engineering*. These techniques help you get better results.

* Be specific about inputs, outputs, and constraints. State the programming language, frameworks, and libraries you want to use. Describe expected behavior or include example input and output.

    ```prompt
    Write a TypeScript function that validates email addresses.
    Return true for valid addresses, false otherwise. Don't use regex.
    Example: validateEmail("user@example.com") returns true
    Example: validateEmail("invalid") returns false
    ```

* Break down complex tasks. Instead of asking for an entire feature at once, decompose it into smaller, well-scoped steps. This approach produces more reliable results and makes it easier to catch problems early.

* Include expected output for verification. Provide test cases, expected results, or acceptance criteria so the AI can verify its own work. This step is one of the highest-leverage things you can do.

    ```prompt
    Implement a rate limiter using the token bucket algorithm.
    Write unit tests that verify: 10 requests/second allowed,
    11th request rejected, bucket refills after 1 second.
    Run the tests after implementing.
    ```

* Avoid vague prompts. A prompt like "make this better" gives the AI no direction. Instead, specify what "better" means: "reduce the time complexity" or "add input validation for null values."

* Iterate with follow-up prompts. Refine responses by adding constraints or corrections in follow-up messages rather than rewriting the entire prompt.

* Course-correct early. If the AI is heading in the wrong direction, [steer it](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md) with a follow-up message to redirect the current request, queue a follow-up request, or stop and send a new prompt.

## Write effective prompts (cont. 1)

    For help deciding whether to steer, restore changes, or start fresh, see [Get an agent back on track](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md).

* Tell the AI to ask clarifying questions. If a task is ambiguous, instruct the AI to ask you questions before proceeding. This leads to more accurate results than guessing at requirements.

Adapt the [prompt examples](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-prompt-examples.md) for your task, including the multi-turn examples for refining a result. For a video introduction, watch [Core principles of prompt engineering with GitHub Copilot](https://www.youtube.com/watch?v=hh1nOX14TyY).

## Provide the right context

The AI responds more accurately when it has relevant context. Use these techniques to point the AI at the right information:

* The AI automatically performs code search to gather relevant context. When your prompt is ambiguous, you can guide the AI by referencing specific files, folders, or symbols in your prompt with #<file>, #<folder>, or #<symbol>.

* To pull information from web pages or GitHub repositories, use #fetch to provide the AI with up-to-date information beyond your codebase or use tools from MCP servers like GitHub MCP.

* Reference VS Code environment context such as source control changes, terminal output, or test failures to help the AI understand the current state of your project and provide more relevant responses.

* Add images or screenshots to let the AI analyze visual content.

* Use the [integrated browser](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md) to preview your app and manually add page elements, screenshots, or console logs as context.

* Give agents [browser tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md) to exercise user flows, inspect the result, fix problems, and verify their changes autonomously.

* [Start a new chat for an unrelated task](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) instead of carrying irrelevant conversation history into the next request.

For more information, see [adding context to chat prompts](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md) and [configuring tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).
