---
title: "Python testing in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python testing in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing-2.md
---

# Python testing in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python testing in Visual Studio Code.

The [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python) builds on the built-in [testing features in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing.md) and provides test discovery, test coverage, and running and debugging tests for Python's built-in [unittest](by-subject/python/3/python-3-library-unittest.md) framework and [pytest](https://docs.pytest.org/).

## Configure tests

When the Python extension is installed and a Python file is open within the editor, a test beaker icon displays on the VS Code Activity Bar representing the Test Explorer view. Opening the Test Explorer shows a Configure Python Tests button if a test framework is not enabled. Selecting Configure Python Tests prompts you to select a test framework and a folder containing the tests. If you use unittest, you also select the file glob pattern used to identify your test files.

 > [!Note]
 > A file glob pattern is a defined string pattern that matches file or folder names based on wildcards to include or not include files.

Configure Python Tests button displayed in the Test Explorer when tests haven't been configured.

Tests can be configured anytime by using the Python: Configure Tests command from the [Command Palette](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) or by setting either python.testing.unittestEnabled or python.testing.pytestEnabled in the Settings editor or settings.json file as described in the VS Code [Settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) documentation. Each framework also has specific configuration settings as described under Test configuration settings for their folders and patterns.

If you enable pytest and it is not currently installed in the activated environment, the Python extension attempts to install it in the background. Furthermore, if both frameworks are enabled, the Python extension only runs pytest.

> [!Note]
> The minimum supported version of pytest for the python extension is 7.0.0.

Once your framework is configured, you can [add and review tests with AI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md). Reuse your project's pytest fixtures or unittest conventions, and run the tests in the same Python environment as your existing tests.

## Test discovery

By default, the Python extension attempts to discover tests once you enable a framework. You can trigger test discovery at any time using the Test: Refresh Tests command from the Command Palette.

> [!Tip]
> python.testing.autoTestDiscoverOnSaveEnabled is set to true by default, meaning that test discovery occurs automatically whenever you add, delete, or update any Python file in the workspace. To disable this feature, set the value to false, which can be done either in the Settings editor or in the settings.json file as described in the VS Code [Settings](https://code.visualstudio.com/docs/getstarted/personalize-vscode.md#configure-settings) documentation. You need to reload the window for this setting to take effect. For more control over files included in auto test discovery, adjust the python.testing.autoTestDiscoverOnSavePattern setting, which defaults to **/*.py.

Test discovery applies the discovery patterns for the current framework (which can be customized using the Test configuration settings). The default behavior is as follows:

- python.testing.unittestArgs: Looks for any Python (.py) file with "test" in the name in the top-level project folder. All test files must be importable modules or packages. You can customize the file matching pattern with the -p configuration setting, and customize the folder with the -t setting.

- python.testing.pytestArgs: Looks for any Python (.py) file whose name begins with "test\_" or ends with "\_test", located anywhere within the current folder and all subfolders.

> [!Tip]
> Sometimes tests placed in subfolders aren't discovered because such test files cannot be imported. To make them importable, create an empty file named __init__.py in that folder.

If the test discovery succeeds, you'll see tests listed in the Test Explorer:

The VS Code Test Explorer for Python tests
