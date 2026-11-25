---
title: "Python testing in Visual Studio Code: Test commands (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python testing in Visual Studio Code: Test commands (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing-6.md
---

# Python testing in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python testing in Visual Studio Code: Test commands (cont. 1).

## Test commands (cont. 1)

| Command Name | Description |
| ------------ | ------------|
| Python: Configure Tests | Configure the test framework to be used with the Python extension.  |
|  Test: Clear All Results | Clear all tests statuses, as the UI persists test results across sessions. |
| Test: Debug All Tests | Debug all discovered tests. Equivalent to Python: Debug All Tests on versions prior to 2021.9. |
|  Test: Debug Failed Tests | Debug tests that failed in the most recent test run. |
|  Test: Debug Last Run | Debug tests that were executed in the most recent test run. |
|  Test: Debug Test at Cursor | Debug the test method where you have your cursor focused on the editor. Similar to Python: Debug Test Method... on versions prior to 2021.9. |
|  Test: Debug Tests in Current File | Debug tests in the file that is currently in focus on the editor. |
|  Test: Go to Next Test Failure | If the error peek view is open, open and move to the peek view of the next test in the explorer that has failed. |
|  Test: Go to Previous Test Failure | If the error peek view is open, open and move to the peek view of the previous test in the explorer that has failed. |
|  Test: Peek Output | Opens the error peek view for a test method that has failed. |
|  Test: Refresh Tests | Perform test discovery and updates the Test Explorer to reflect any test changes, addition, or deletion. Similar to Python: Discover Tests on versions prior to 2021.9. |
|  Test: Rerun Failed Tests | Run tests that failed in the most recent test run. Similar to Python: Run Failed Tests on versions prior to 2021.9.  |
|  Test: Rerun Last Run | Debug tests that were executed in the most recent test run.  |
|  Test: Run All Tests |  Run all discovered tests. Equivalent to Python: Run All Tests on versions prior to 2021.9.  |
|  Test: Run All Tests with Coverage |  Run all discovered tests and calculate how much of your code is covered by your tests.  |

## Test commands (cont. 2)

| Command Name | Description |
| ------------ | ------------|
|  Test: Run Test at Cursor |  Run the test method where you have your cursor focused on the editor.  Similar to Python: Run Test Method... on versions prior to 2021.9. |
|  Test: Run Test in Current File | Run tests in the file that is currently in focus on the editor. Equivalent to Python: Run Current Test File on versions prior to 2021.9. |
|  Test: Show Output | Open the output with details of all the test runs. Similar to Python: Show Test Output on versions prior to 2021.9. |
|  Testing: Focus on Test Explorer View | Open the Test Explorer view. Similar to Testing: Focus on Python View on versions prior to 2021.9. |
|  Test: Stop Refreshing Tests | Cancel test discovery. |

## Test configuration settings

The behavior of testing with Python is driven by general UI settings provided by VS Code, and settings that are specific to Python and to whichever framework you've enabled.

## General UI settings

The settings that affect the UI of the testing features are provided by VS Code itself, and can be found in the [VS Code Settings editor](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) when you search for "Testing".

## General Python settings

| Setting<br/>(python.testing.) | Default | Description |
| --- | --- | --- |
| autoTestDiscoverOnSaveEnabled | true | Specifies whether to enable or disable auto run test discovery when saving a test file. You may need to reload the window after making changes to this setting for it to be applied. |
| cwd | null | Specifies an optional working directory for tests. The presence of this setting dynamically adjusts the --rootdir argument for pytest. |
| autoTestDiscoverOnSavePattern | **/*.py | Specifies a glob pattern that determines which file changes trigger auto test discovery when autoTestDiscoverOnSaveEnabled is true. |
| debugPort | 3000 | Port number used for debugging of unittest tests. |
| promptToConfigure | true | Specifies whether VS Code prompts to configure a test framework if potential tests are discovered. |
