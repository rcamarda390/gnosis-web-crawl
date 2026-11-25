---
title: "Testing: Run and debug tests"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Testing: Run and debug tests."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing-5.md
---

# Testing

> Source: https://code.visualstudio.com/docs/debugtest/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Testing: Run and debug tests.

## Run and debug tests

After the discovery of the tests in your project, you can run and debug your tests, and view test results directly from within VS Code.

In the Test Explorer, use the controls in the section heading to run or debug all tests. You can also run or debug specific tests in the tree view by selecting the run/debug icon on a specific node.

Run and debug tests in Test Explorer

As you're viewing the test code in the editor, use the play control in the editor gutter to run the test at that position.

Run and debug tests in editor gutter

Right-click on the gutter control to view other actions, such as debugging the test.

> [!TIP]
> Configure the default testing action for the gutter control by using the setting(testing.defaultGutterClickAction) setting.

After you run one or more tests, the editor gutter and tree view in the Test Explorer display the corresponding test status (passed/failed). When a test fails, notice that the test error message is shown as an overlay in the editor.

Screenshot that shows a test error message overlay in the editor.

Use the Show Output button in the Test Explorer to view the test output in the Test Results panel.

Test Results panel

> [!TIP]
> For help with a current failure, hover over the failed test in the Test Explorer and select Fix Test Failure (sparkle icon). You can also attach failure output to chat. Review the suggested change against the expected behavior, then rerun the test and related tests. See [Investigate test failures](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md) for how to distinguish a test problem from an implementation bug.

Screenshot showing the Test Explorer, highlighting the "Fix Test Failure" button, and the editor that shows a suggestion from Copilot on how to fix the failing test.

## Test coverage

Test coverage is a measure of how much of your code is covered by your tests. It helps you identify areas of your code that are not being tested. VS Code supports running tests with coverage and viewing the coverage results if the corresponding testing extension support test coverage.

You can run tests with coverage, just like you can run and debug tests. Use corresponding the actions in the Test Explorer view, editor gutter, or commands in the Command Palette (kb(workbench.action.showCommands)).

Run tests with coverage

After you run tests with coverage, you can view the coverage results in different locations:

* In the Test Coverage view

    A tree view shows the tests with their coverage percentage. A color indicator also gives a visual cue about the coverage percentage. Hover over each line to see more details about the coverage results.

Test Coverage view

* As an overlay in the editor

    For code files that have test coverage, the editor shows a color overlay in the gutter to indicate which lines are covered by tests or not. When you hover over the gutter, notice that for covered lines, there is also an indicator for the number of times the line was executed. You can also select the Show Inline Coverage button in the editor title bar or use the Test: Show Inline Coverage command (kb(testing.toggleInlineCoverage)) to toggle the coverage overlay.

View coverage in editor

* In the Explorer view, which shows the coverage percentage of your code files

    The Explorer view shows the coverage percentage of your code files. Hover over a file or node in the Explorer to see more details about the coverage results.

View coverage in Explorer view

* In the diff editor

    If you have a diff editor open, the coverage results are also shown in the diff editor, similar to how they're shown in the editor.

* In the Test Coverage toolbar

## Test coverage (cont. 1)

	The Test Coverage toolbar in the editor shows the test coverage results, lets you navigate between uncovered code blocks, and toggle inline coverage. Enable the Test Coverage toolbar with the setting(testing.coverageToolbarEnabled) setting.

Test Coverage toolbar
