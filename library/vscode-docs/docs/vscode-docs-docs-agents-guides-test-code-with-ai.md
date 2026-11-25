---
title: "Test existing code with AI"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/test-code-with-ai.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Test existing code with AI."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai-2.md
---

# Test existing code with AI

> Source: https://code.visualstudio.com/docs/agents/guides/test-code-with-ai.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Test existing code with AI.

Adding tests to an existing project involves more than generating test code. You need to identify which behavior matters, follow the project's conventions, and verify that the assertions catch incorrect results.

This guide shows you how to use an agent in Visual Studio Code to add tests for existing code, run them, investigate failures, and review the result. Start with one function or module, then expand coverage after you validate the first set of tests.

The walkthrough uses the Copilot harness in the Chat view to collaborate over code in the current workspace. To compare this approach with assigning higher-level tasks in the Agents window, see [Choose how you work](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).

## Prerequisites

* [Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md).
* Open an existing project in VS Code.
* Install the project's dependencies and any runtime needed to run its tests.

A testing extension is optional for running tests in the terminal. To discover and run tests in the Test Explorer, install an appropriate [testing extension](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing.md).

## Identify the testing setup

Reuse the project's framework and test conventions instead of introducing a new test runner. This helps new tests work with existing test commands and avoids adding a second setup to maintain.

Match the runtime or interpreter, working directory, environment setup, and runner options to the project's usual test run. An agent's terminal command doesn't necessarily use the same configuration as Test Explorer.

1. Open the Chat view (kb(workbench.action.chat.open)), start a new chat, and select Copilot as the Session Target and Agent from the agent picker.

1. Ask the agent to inspect the project before making changes:

    ```prompt
    Inspect this project's testing setup. Identify the test framework,
    where tests belong, and the commands for running a single test file
    and the related suite. Include the runtime or interpreter, working
    directory, required environment setup, and runner options.
    Find an existing test that demonstrates the project's naming,
    assertions, and mocking conventions.
    Do not edit files or install dependencies.
    ```

1. Confirm that the identified commands use the intended environment and test selection, then ask the agent to run the relevant existing tests as a baseline. Record any failures so you can distinguish them from failures introduced by new tests.

If the project has no tests, ask the agent to propose a framework and a minimal setup first. Review the proposal before asking it to install dependencies or change configuration.

If tests pass in Test Explorer but fail in the agent's terminal, compare the environment, runner options, and selected tests before changing assertions or implementation code. Provide a known working command and the failure output to help the agent isolate the difference.

> [!TIP]
> To reuse your testing conventions and safeguards across sessions, see Make the workflow repeatable.
