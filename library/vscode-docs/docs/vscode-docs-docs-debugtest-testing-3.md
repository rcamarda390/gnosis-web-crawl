---
title: "Testing: Write tests with AI"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Testing: Write tests with AI."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing-4.md
---

# Testing

> Source: https://code.visualstudio.com/docs/debugtest/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Testing: Write tests with AI.

## Write tests with AI

An agent can help add tests, run the project's test command, and investigate failures. You still need to review the assertions and verify the results. Start with one function or module rather than asking for tests for the entire project.

The following workflow uses the Copilot harness in the Chat view, alongside your code. Both the Chat view and the Agents window run agents; see [Choose how you work](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md) to choose an interface for your work.

1. [Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md), open your project, and install the project's dependencies.

1. Open the Chat view (kb(workbench.action.chat.open)), start a new chat, and select Copilot as the Session Target and Agent as the agent.

1. [Attach the source file, a representative test if available, and relevant requirements](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md). Ask the agent to inspect the existing framework and propose cases before editing:

    ```prompt
    Propose tests for the attached code using this project's existing
    framework and test helpers. Use the supplied requirements to define
    expected results, including boundary and error cases.
    Identify the targeted test command and any setup requirements.
    Do not edit files or install dependencies yet.
    ```

1. Review the proposed cases. Once you agree on the expected behavior, ask the agent to add and run the tests without changing implementation code. Request the exact command, pass and fail counts, and any skipped tests.

1. [Review the diff](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) and run the tests yourself. Check that assertions test the intended behavior and that unrelated files remain unchanged. Treat tests that couldn't run as unverified.

If a test fails, identify whether the cause is test setup, an incorrect expectation, or an implementation bug before accepting a fix. Don't weaken assertions, skip tests, or change expected values solely to obtain a passing result.

## Write tests with AI (cont. 1)

For a complete walkthrough, follow [Test existing code with AI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md). It covers baseline tests, failure diagnosis, assertion quality, and coverage. An agent can run test commands in the terminal without a testing extension; Test Explorer discovery still requires an appropriate extension.

To develop new behavior rather than cover existing code, follow [test-driven development with AI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-driven-development-guide.md), with review checkpoints between writing a failing test, implementing the behavior, and refactoring.

To reuse project testing conventions, add [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md).
