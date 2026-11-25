---
title: "Test existing code with AI: Define the behavior to test"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/test-code-with-ai.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Test existing code with AI: Define the behavior to test."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai-3.md
---

# Test existing code with AI

> Source: https://code.visualstudio.com/docs/agents/guides/test-code-with-ai.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Test existing code with AI: Define the behavior to test.

## Define the behavior to test

Choose a small scope and describe its expected behavior. A focused set of tests is easier to review for missing cases and incorrect assumptions. Include the source file and a representative existing test as [context in your prompt](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md) so the agent can follow the project's patterns.

Use requirements or documented behavior to define expected results. Asking the agent to infer every expectation from the implementation risks generating tests that preserve an existing bug.

For example, if your project has a username validator with the following requirements, adapt this prompt to its function and file names:

```prompt
Propose unit tests for `validateUsername` without editing files yet.
The requirements are:
* Accept names containing 3 to 20 ASCII letters, digits, or underscores.
* Reject names outside that length range.
* Reject spaces and other characters.

Include valid examples, both length boundaries, and invalid inputs.
Compare the proposed cases with existing tests and identify missing
coverage. Flag any behavior that needs clarification.
```

Review the proposed cases before generating code. For this example, useful boundary cases include lengths of 2, 3, 20, and 21. Testing at and just outside each limit helps catch off-by-one errors. Decide separately how inputs such as null should behave if the contract doesn't specify them, so the agent doesn't invent a requirement.

## Add tests without changing implementation code

Keeping implementation code unchanged lets the tests expose existing bugs and keeps any fixes separate for review. After you agree on the cases, ask the agent to implement _only_ the tests:

```prompt
Add the agreed tests using the existing framework and test conventions.
Reuse existing test helpers where appropriate. Do not change implementation
code, add dependencies, or refactor unrelated tests.
Keep expected results explicit rather than computing them with the
function under test.
```

Inspect the generated tests. Check that they call the intended code and assert observable results, rather than only checking that execution completes. Keep expected results independent of the function under test: if the test uses that function to calculate the expected value, the same bug can affect both values and let the test pass.

## Run tests and investigate failures

Start with the smallest test selection that covers the changes to get faster feedback and make failures easier to isolate. Ask the agent:

```prompt
Run the new tests with the project's existing test command. Report the
command, the pass and fail counts, and any skipped tests. If tests fail,
explain whether the cause is test setup, an incorrect expectation, or
a possible implementation bug. Do not change implementation code or weaken
assertions to make the tests pass.
```

The agent can use available [tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) to run tests and inspect their output. Review commands before approving execution. If execution is blocked or the required environment is unavailable, run the command yourself and provide the failure output. Treat tests that weren't run as unverified.

Identify the cause before accepting a fix. A failing test can reveal a bug, but it can also reflect faulty test setup or an incorrect expectation:

* Test setup problem: correct imports, fixtures, or configuration, then rerun the tests.
* Incorrect expectation: compare the assertion with the agreed requirements before changing it.
* Implementation bug: keep the test that exposes the defect and decide whether to fix the implementation as a separate step.

Don't accept deleted assertions, skipped tests, or changed expected values solely to obtain a passing result. After the targeted tests pass, run the related suite to check for interactions with existing tests.

### Use Test Explorer assistance

If a testing extension exposes a failing test in the Test Explorer, hover over the failed test and select Fix Test Failure (sparkle icon) to request help from Copilot. Review the suggested change against the expected behavior before accepting it, then rerun the test.
