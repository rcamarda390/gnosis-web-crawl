---
title: "Testing: Automatic test discovery in Testing view"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Testing: Automatic test discovery in Testing view."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing-3.md
---

# Testing

> Source: https://code.visualstudio.com/docs/debugtest/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Testing: Automatic test discovery in Testing view.

## Automatic test discovery in Testing view

The Testing view provides a centralized place to manage and run your tests. You can get to the Testing view by selecting the beaker icon (<i class="codicon codicon-beaker"></i>) in the Activity Bar. You can also use the Testing: Focus on Test Explorer View command in the Command Palette (kb(workbench.action.showCommands)).

If you have a project with tests, the Test Explorer view discovers and lists the tests in your workspace. By default, the discovered tests are displayed in a tree view in the Test Explorer. The tree view matches the hierarchical structure of your tests, making it easy to navigate and run your tests.

Screenshot that shows VS Code with the Test Explorer showing the tests, matching the test code that is shown in the editor.

You can run tests from the Test Explorer by selecting the play button. Learn more about running and debugging tests in the Run and debug tests section.

> [!TIP]
> Navigate to the test code by double-clicking on the test in the Test Explorer view. If you select a test that failed, the editor opens the test file, highlights the failed test, and shows the error message.

If you have many tests, you can use the filtering options to quickly find the tests you're interested in. You can use the Filter button to filter tests by status or only show tests for the current file. You can also use the search box to search for specific tests by name or use the @ symbol to search by status.

Test Explorer view with filtering options

In the More Actions menu, you can access more functionality, such as sort and display options.

If you add new tests or change your tests, use the Refresh Tests button to refresh the list of tests in the Test Explorer. You can also use the Test Explorer: Reload tests command in the Command Palette (kb(workbench.action.showCommands)).

## Automatic test discovery in Testing view (cont. 1)

> [!NOTE]
> Depending on the testing extension, you might first have to configure the test framework or test runner to discover the tests in your project. For more information, consult the documentation of the testing extension. For AI-assisted setup, [identify the project's framework and test commands](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md) before making changes.
