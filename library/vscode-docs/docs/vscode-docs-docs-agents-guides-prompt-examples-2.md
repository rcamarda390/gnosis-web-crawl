---
title: "Prompt examples: Testing and quality assurance"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/prompt-examples.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Prompt examples: Testing and quality assurance."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-prompt-examples.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-prompt-examples-3.md
---

# Prompt examples

> Source: https://code.visualstudio.com/docs/agents/guides/prompt-examples.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prompt examples: Testing and quality assurance.

## Testing and quality assurance

Use Agent to generate tests or fix failing tests. Provide the expected behavior and use the project's existing test framework. For a complete workflow, see [Add tests to existing code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md).

```prompt
Add unit tests for the attached user service using the existing test framework.
Cover normal inputs, empty inputs, and error cases without changing implementation
code. Run the tests and report the command, results, and anything you couldn't run.
```

```prompt
Investigate the attached test failure before changing code.
Explain whether the cause is test setup, an incorrect expectation, or an
implementation bug. Propose a fix and wait for my approval before applying it.
Do not delete assertions, skip tests, or change expected results just to make
the tests pass.
```

After you agree on the cause and fix:

```prompt
Apply the agreed fix without changing unrelated code.
Run the relevant tests and report the command, results, and any tests not run.
```

## Debugging and fixing issues

Use Agent for fixing issues across files, or Ask to understand the root cause first.

```prompt
Investigate the attached compiler or lint errors.
Fix the root cause without suppressing diagnostics or changing unrelated code.
Rerun the command that reported the errors and summarize the remaining failures.
```

```prompt-ask
Explain why the selected function returns undefined for the input I provided.
Trace the return path without changing files.
```

## Working with source control

Attach the diff you want to discuss. Use Ask to summarize changes, draft release documentation, or choose a recovery action before changing Git history.

```prompt-ask
Summarize the attached diff. Group the changes by behavior and flag anything
that needs further review.
```

```prompt-ask
Draft release notes from the attached diff. Focus on user-visible changes
and flag claims that need verification. Do not edit files.
```

Before undoing a commit, establish whether it has been shared and which changes you want to keep:

```prompt-ask
Help me choose how to undo my most recent commit while keeping all file changes.
First ask whether it has been pushed or shared and whether I have uncommitted
changes. Explain an option that avoids rewriting shared history.
Do not run commands or change the repository.
```

Review the [Git undo and discard options](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) before taking action.

## Working with external resources

Use #fetch to reference content from the web or use the GitHub MCP server to search for code examples in public GitHub repositories.

```prompt
How do I use the 'useState' hook in react 18? #fetch https://18.react.dev/reference/react/useState#usage
```

```prompt
Build an API endpoint to fetch address info, use the template from GitHub repo contoso/api-templates
```

```prompt
Recommend extensions for the languages used in this workspace.
Explain what each adds and do not install anything.
```

## Terminal and command-line tasks

Use [terminal inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md) to get help with shell commands and terminal operations.

```prompt
How do I install npm packages?
```

```prompt
List the top 5 largest files in the src directory
```

## Multi-turn conversation examples

Chat supports follow-up prompts within the same session. Use multi-turn conversations to iterate on results and refine the AI's output.

First prompt:

```prompt
Create a REST API with Express.js that has endpoints for users and products
```

Follow-up prompts:

```prompt
Add input validation and error handling to both endpoints
```

```prompt
Now add unit tests for the validation logic
```

By building on earlier responses, the AI maintains context from the previous steps and generates more coherent code.
