---
title: "Practice test-driven development with AI: Red: add and run a failing test"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Practice test-driven development with AI: Red: add and run a failing test."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-driven-development-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-driven-development-guide-3.md
---

# Practice test-driven development with AI

> Source: https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Practice test-driven development with AI: Red: add and run a failing test.

## Red: add and run a failing test

1. Ask the agent to add only the tests for the first increment:

    ```prompt
    Add focused tests for validateUsername using the existing test framework.
    For this increment, "ab" must return false and "abc" must return true.
    Keep expected values explicit and independent of the implementation.

    Do not implement the behavior or refactor existing code. If a new
    function or type needs a minimal placeholder for tests to execute,
    explain what is needed and wait for approval.

    Run the targeted tests. Report the command, actual failure, and why
    it demonstrates missing behavior rather than a test setup problem.
    Stop after the test run so I can review it.
    ```

1. Review the test code and failure output. Confirm that the tests call the intended code and fail on the expected behavior, not an unrelated import, dependency, or configuration error.

If the tests already pass, the selected behavior might already exist. Review the assertions and choose the next missing behavior; don't break correct code to manufacture a failing test.

## Green: implement the behavior

After you confirm the red-phase result, ask for the smallest implementation that satisfies the current tests:

```prompt
Implement the behavior covered by the failing tests. Preserve existing
behavior and follow the project's conventions. Do not add unrelated
features, dependencies, or refactoring.

Do not delete or weaken assertions, skip tests, or change expected values
to make the suite pass. If a test conflicts with the agreed requirements,
explain the conflict before changing it.

Run the targeted tests and the related suite. Report results, including
failures, skipped tests, and anything you couldn't run. Stop for review.
```

Review the implementation diff and actual test output. The current tests should pass without changing their meaning, and previously passing related tests should remain passing.

If a test fails, [identify whether the cause is setup, the expectation, or the implementation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md) before accepting another edit.

## Refactor: improve structure without changing behavior

Refactor only when the passing implementation needs cleanup. A cycle doesn't require a refactor if the code is already clear.

```prompt
Review the passing implementation for a small, useful refactor.
If none is needed, say so and leave the files unchanged.

If you refactor, preserve observable behavior and the existing assertions.
Do not add functionality or unrelated cleanup. Run the targeted tests and
related suite afterward, then summarize the changes and results for review.
```

[Review the diff](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) and confirm that the tests still pass. If the refactor requires changing assertions, check whether the tests depend on implementation details or the proposed change alters behavior.

Repeat the cycle for the next requirement. In the username example, add cases at lengths 20 and 21, then cover allowed and disallowed characters. Keep each increment small enough to review.

## Make the workflow repeatable

Once the workflow works in your project, save its conventions rather than repeating them in every request.
