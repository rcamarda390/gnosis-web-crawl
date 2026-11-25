---
title: "Testing with C# Dev Kit: Code coverage in C# Dev Kit"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Testing with C# Dev Kit: Code coverage in C# Dev Kit."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-testing.md
---

# Testing with C# Dev Kit

> Source: https://code.visualstudio.com/docs/csharp/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Testing with C# Dev Kit: Code coverage in C# Dev Kit.

## Code coverage in C# Dev Kit

C# Dev Kit now supports code coverage via the VS Code Code Coverage APIs. This feature allows you to measure the effectiveness of your tests by showing which lines of code are executed during testing and which are not.

Code coverage is a metric that tracks the percentage of your codebase executed by automated tests. It helps identify untested
sections of code and improves the quality of your testing by ensuring comprehensive coverage.

> Note: To enable code coverage, ensure you have the latest version of C# Dev Kit installed.

To run your tests with code coverage, follow these steps:
  - 1. Open the Test Explorer from the Activity Bar.
  - 2. Select and Run Your Tests with Coverage: choose the tests you want to run and execute them with coverage.
  - 3. View coverage data: code coverage data is automatically generated and displayed alongside your test results in the Test Explorer.

If you have generated a coverage report and want to view the result in VS Code:
  - 1. Use the Command Palette: Open the Command Palette (kb(workbench.action.showCommands)) and search for "Test: Show Coverage" to access the coverage data.
  - 2. View code coverage highlighted in the editor:
      - Green lines: Indicate tested code.
      - Red lines: Indicate untested code.
  - 3. Test Explorer summary: The Test Explorer provides an overall coverage summary and allows you to explore specific files or methods that require additional testing.

To improve test coverage of your code:
  - Examine the coverage report (in the Test Explorer or editor) to identify areas marked in red,
indicating untested code.
  - Create new tests to cover the untested areas highlighted in the report.
  - Rerun the tests and review the updated coverage to ensure your code is well-tested.

## View test results

After running/debugging the test cases the state of the related test items will be updated in both editor decorations and the Test Explorer.

View test results

You can select the links in the stack trace to navigate to the source location.

## VS Code testing commands

There are testing commands (for example, Run All Tests) that can be found by searching for Test: in the Command Palette (kb(workbench.action.showCommands)).

Testing command in Command Palette

## VS Code testing settings

There are VS Code settings specific to testing that can be found by searching for Testing in the Settings editor (kb(workbench.action.openSettings)).

Testing settings
