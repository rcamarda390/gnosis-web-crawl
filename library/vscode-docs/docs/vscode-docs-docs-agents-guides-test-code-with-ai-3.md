---
title: "Test existing code with AI: Review assertions and coverage"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/test-code-with-ai.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Test existing code with AI: Review assertions and coverage."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai-2.md
---

# Test existing code with AI

> Source: https://code.visualstudio.com/docs/agents/guides/test-code-with-ai.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Test existing code with AI: Review assertions and coverage.

## Review assertions and coverage

Before keeping the changes, [review the diff](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) and test output:

* Confirm that each assertion checks an agreed requirement, including relevant boundary and error cases.
* Check that tests are independent and don't rely on live services, shared mutable state, or timing unless those dependencies are intentional. Accidental dependencies can make tests pass or fail depending on execution order or environment.
* Verify that mocks don't replace the behavior the tests are supposed to exercise. Otherwise, a passing test might only confirm the mock's configured response.
* Confirm that implementation code and unrelated files remain unchanged.
* Check the actual execution results, including failures and skipped tests, rather than relying only on the agent's summary.

If your runner supports [test coverage](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing.md), use it to find untested branches and decide which behavior to cover next. Coverage shows which code executed, not whether the assertions are correct. A passing suite, even with high coverage, doesn't prove that the implementation is correct.

## Make the workflow repeatable

Save the test commands, framework, mocking conventions, and test-quality safeguards in your project's [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md). This helps the agent follow the same guidance across sessions without you repeating it in every prompt. Keep the instructions in version control to share them with your team.

Alongside your project's conventions, include safeguards such as:

```markdown
* Do not delete or weaken assertions, skip tests, or change expected
  values solely to make failing tests pass.
* If an assertion appears incorrect, explain why and ask for confirmation
  before changing it.
* Run the relevant tests after changes. Report failures, skipped tests,
  and tests you could not run.
```

Custom instructions guide the agent but don't enforce these safeguards. Review the diff and test results even when instructions are in place.

## Next steps

* Follow a complete workflow to [fix an API bug with an agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents.md).
* Practice [test-driven development with AI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-driven-development-guide.md), with review checkpoints between writing a failing test, implementing behavior, and refactoring.
* Try [testing web apps with browser agent tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-browser-agent-testing-guide.md).
