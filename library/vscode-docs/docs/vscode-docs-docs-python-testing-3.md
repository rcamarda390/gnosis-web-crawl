---
title: "Python testing in Visual Studio Code: Run tests with coverage"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python testing in Visual Studio Code: Run tests with coverage."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing-4.md
---

# Python testing in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python testing in Visual Studio Code: Run tests with coverage.

## Run tests with coverage

To run tests with coverage enabled, select the coverage run icon in the Test Explorer or the Run with coverage option from any menu you normally trigger test runs from. The Python extension runs coverage using the [pytest-cov](https://pypi.org/project/pytest-cov/) plugin if you are using pytest, or with [coverage.py](https://coverage.readthedocs.io/) for unittest.

> [!Note]
> Before running tests with coverage, make sure to install the correct testing coverage package for your project.
> Branch coverage is only supported on coverage versions >= 7.7.

Once the coverage run completes, lines are highlighted in the editor for line-level coverage. Test coverage results appear as a "Test Coverage" sub-tab in the Test Explorer, which you can also navigate to with Testing: Focus on Test Coverage View in the Command Palette (kb(workbench.action.showCommands)). On this panel, you can view line coverage metrics for each file and folder in your workspace, as well as branch coverage, if relevant.

<video src="images/testing/python-coverage.mp4" title="Video showing Gif showing running Python tests with coverage." autoplay loop controls muted></video>

For finer grain control of your coverage run when using pytest, you can edit the python.testing.pytestArgs setting to include your specifications. When the pytest argument --cov exists in python.testing.pytestArgs, the Python extension will make no additional edits to coverage args, to allow your customizations to take effect. If there is no --cov argument found, the extension will add --cov=. to the pytest args prior to run to enable coverage at the workspace root.

For more information on test coverage, visit VS Code's [Test Coverage documentation](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing.md).

## Debug tests

To debug tests, right-click on the gutter decoration next to the function definition and select Debug Test, or select the Debug Test icon next to that test in the Test Explorer.

Debug Test icon in the Test Explorer

> [!Note]
> Running or debugging a test does not automatically save the test file. Always be sure to save changes to a test before running it, otherwise you'll likely be confused by the results because they still reflect the previous version of the file!

You can use the following commands from the Command Palette to debug tests:

- Test: Debug All Tests - Launches the debugger for all tests in your workspace.
- Test: Debug Tests in Current File - Launches the debugger for the tests you have defined in the file you have open in the editor.
- Test: Debug Test at Cursor - Launches the debugger only for the method where you have your cursor focused on the editor. You can also use the Debug Test icons in Test Explorer to launch the debugger for all tests in a selected scope and all discovered tests.

You can also change the default behavior of clicking on the gutter decoration to debug tests instead of run, by changing the testing.defaultGutterClickAction setting value to debug in your settings.json file.

The debugger works the same for tests as for other Python code, including breakpoints, variable inspection, and so on. To customize settings for debugging tests, you can specify test debug configs in either the launch.json or settings.json files in the .vscode folder from your workspace by adding the "purpose": ["debug-test"] to your config. This configuration will be used when you run Test: Debug All Tests, Test: Debug Tests in Current File and Test: Debug Test at Cursor commands.

For example, the configuration below in the launch.json file disables the justMyCode setting for debugging tests:
