---
title: "Python testing in Visual Studio Code: Test discovery (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python testing in Visual Studio Code: Test discovery (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing-3.md
---

# Python testing in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python testing in Visual Studio Code: Test discovery (cont. 1).

## Test discovery (cont. 1)

When triggering test discovery directly from the Test Explorer, you can also cancel an ongoing test discovery call. Use the Cancel button, which replaces the Refresh button during discovery.

Cancel test discovery button in the Test Explorer.

If discovery fails (for example, the test framework isn't installed or you have a syntax error in your test file), you'll see an error message displayed in the Test Explorer including a link to the logs. You can check the Python output panel to see the entire error message (use the View > Output menu command to show the Output panel, then select Python from the dropdown on the right side).

Discovery failure error messaged displayed in the Test Explorer

## Run tests

You can run tests using any of the following actions:

- With a test file open, select the green run icon that is displayed in the gutter next to the test definition line, as shown in the previous section. This command runs only that one method.

Run test icon displayed on the gutter when the test file is open in the editor

- From the Command Palette, by running any of the following commands:
  - Test: Run All Tests - Runs all tests that have been discovered.
  - Test: Run Tests in Current File - Runs all tests in a file that is open in the editor.
  - Test: Run Test at Cursor - Runs only the test method under your cursor in the editor.

- From the Test Explorer:

  - To run all discovered tests, select the play button at the top of Test Explorer:

Running all tests through Test Explorer

  - To run a specific group of tests, or a single test, select the file, class, or test, then select the play button to the right of that item:

Running tests at specific scopes through Test Explorer

  - You can also run a selection of tests through the Test Explorer. To do that, kbstyle(Ctrl+Click) (or kbstyle(Cmd+Click) on macOS) on the tests you wish to run, right-click on one of them and then select Run Test.

After a test run, VS Code displays results directly in the editor as gutter decorations. Failed tests will also be highlighted in the editor, with a Peek View that displays the test run error message and a history of all of the tests' runs. You can press kbstyle(Escape) to dismiss the view, and you can disable it by opening the User settings (Preferences: Open Settings (UI) command in the Command Palette) and changing the value of the Testing: Automatically Open Peek View setting to never.

In the Test Explorer, results are shown for individual tests and any classes and files containing those tests. Folders will display a failure icon if any of the tests within that folder did not pass.

Test results on a unittest class and in Test Explorer

## Run tests (cont. 1)

VS Code also shows test results in the Test Results panel.

Test results in the Test Results panel
