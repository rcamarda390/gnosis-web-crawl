---
title: "Build and validate a web app with browser tools: Step 3: Run the acceptance checks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/browser-agent-testing-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Build and validate a web app with browser tools: Step 3: Run the acceptance checks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-browser-agent-testing-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-browser-agent-testing-guide-3.md
---

# Build and validate a web app with browser tools

> Source: https://code.visualstudio.com/docs/agents/guides/browser-agent-testing-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Build and validate a web app with browser tools: Step 3: Run the acceptance checks.

## Step 3: Run the acceptance checks

Ask the agent to interact with the app without changing it during the check:

```prompt
Open index.html in the integrated browser and check the calculator by
selecting its buttons. Start each independent check with Clear.

Verify:
* Each digit button from 0 to 9 displays that digit after Clear.
* 3 + 5 = 8, 9 - 4 = 5, 6 * 7 = 42, and 8 / 2 = 4.
* Entering 9 + and then Clear displays 0. Entering 2 + 3 = afterward
  returns 5, without retaining the previous operation.
* 7 / 0 = displays Error, not Infinity or NaN.

Do not edit files. Report each check's actions, expected result, actual
result, and pass or fail status. Mark checks you couldn't run as unverified.
```

Review the browser tool calls and reported results. A screenshot can support a visual observation, but it doesn't show that every interaction passed. If the agent can't open the page or complete an action, resolve that problem before treating the check as verified.

The following video illustrates browser interaction with a calculator. Your generated layout and tool sequence might differ.

<video src="../images/browser-agent-testing-guide/agent-testing-calculator.mp4" title="Video showing the agent testing the calculator in the integrated browser." autoplay loop controls muted></video>

## Step 4: Reproduce and fix a defect

If an acceptance check failed, use that failure for this step. If all checks passed, introduce a controlled defect to practice the workflow:

```prompt
Introduce only this defect in the calculator: dividing by zero displays
Infinity instead of Error. Keep the JavaScript syntactically valid and
leave all other behavior unchanged. Do not fix the defect yet.
```

Review the diff to confirm that only the intended behavior changed. Then reproduce the defect before requesting a fix:

```prompt
Reload the calculator to use the saved code. Select Clear, enter 7 / 0 =,
and report the actual display value. It should be Error.
Do not edit files during this check.
```

After you observe the incorrect result, ask for a focused fix:

```prompt
Fix the division-by-zero behavior so the display shows Error.
Avoid unrelated changes.

Reload the page and repeat the failing interaction. Then rerun every
acceptance check from the earlier request, starting each with Clear.
Report the actual results and any checks you couldn't complete.
```

For a different defect, replace the division-by-zero case with the actions and expected result from the failed check.

Review the fix and verification output. Reload after code changes so the agent checks the updated app, not a page still running the previous code.

## Keep regression coverage

Browser interaction during a chat isn't a saved automated test. To catch the same defect after future changes, add regression coverage to your project's test suite.

Use unit tests for isolated calculation behavior and browser tests for behavior that depends on the UI. Reuse an existing framework rather than introducing a second runner:

```prompt
Add a regression test for the defect we fixed using the project's existing
test framework and conventions. Verify the expected behavior, not the
implementation details, and run the relevant tests.

If no suitable test framework exists, propose a minimal setup and wait
for approval before installing dependencies or changing configuration.
```

Review the assertions and execution output. See [Test existing code with AI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md) for guidance on test quality, failures, and coverage.
