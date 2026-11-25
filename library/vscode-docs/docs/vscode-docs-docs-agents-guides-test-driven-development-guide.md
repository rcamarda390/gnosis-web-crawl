---
title: "Practice test-driven development with AI"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Practice test-driven development with AI."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-driven-development-guide-2.md
---

# Practice test-driven development with AI

> Source: https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Practice test-driven development with AI.

Test-driven development (TDD) starts with a test that detects missing behavior, followed by the implementation that makes it pass. You then refactor while keeping the tests passing. These small [red-green-refactor cycles](https://martinfowler.com/bliki/TestDrivenDevelopment.html) give you evidence for each change.

This guide shows you how to use an agent in Visual Studio Code for each phase, with a review checkpoint before you move to the next. Use the Copilot harness in the Chat view and your own repository. Custom agents and handoffs aren't required.

If you want to cover behavior that already exists rather than develop new behavior, start with [Test existing code with AI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md).

## Prerequisites

* [Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md).
* Open your repository in VS Code.
* Install the project's dependencies and confirm that its test command runs from the integrated terminal.

If the project has no testing setup, [choose a framework and establish a test command](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md) before starting the TDD cycle.

## Keep a review checkpoint between phases

Use separate requests for each phase instead of asking the agent to implement the entire feature at once.

| Phase | Agent's task | Evidence to review before continuing |
|-------|--------------|--------------------------------------|
| Red | Add a focused test without implementing the behavior. | The test runs and fails because the expected behavior is missing. |
| Green | Implement the behavior without weakening the test. | The new test and relevant existing tests pass. |
| Refactor | Improve the structure without changing behavior, if needed. | The tests still pass and the diff stays within scope. |

One agent can handle all three phases. Your separate requests and review checkpoints keep you involved; separate custom agents are an optional way to reuse the roles.

## Establish the baseline

1. Open the Chat view (kb(workbench.action.chat.open)), start a new chat, and select Copilot as the Session Target and Agent from the agent picker.

1. Ask the agent to identify and run the relevant existing tests:

    ```prompt
    Inspect this project's test framework, test locations, and conventions.
    Identify the commands for a focused test run and the related suite.
    Run the relevant existing tests and report any failures or skipped tests.
    Do not edit files, install dependencies, or change configuration.
    ```

1. Review the output and record existing failures. Resolve setup problems before proceeding so you can distinguish a new failing assertion from a test that can't run.

## Define one behavior

Describe the expected behavior independently of the current implementation. Choose a small increment rather than asking the agent to generate a complete feature and its tests.

For example, suppose you're adding a username validator with this contract:

* Accept names containing 3 to 20 ASCII letters, digits, or underscores.
* Reject names outside that length range.
* Reject spaces and other characters.

Start with the minimum length rule: ab is invalid and abc is valid. Later cycles can cover the maximum length and allowed characters. Adapt the function name and file paths to your project, and clarify unspecified inputs, such as null, before testing them.
